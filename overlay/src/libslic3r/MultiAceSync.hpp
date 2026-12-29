#pragma once
// Transactional Prepare-sync planner + printer address guard for the
// durable Snapmaker Orca based slicer. Pure logic, no GUI/network:
// the GUI layer fetches state on a worker thread, then asks here for a
// plan and applies it in one Undo step, or discards it untouched.
// Rules (Fabrice, proven on the Orca 2.5 line): real lane colors in
// Prepare badges AND object, filaments outside the ACE preserved,
// manual rows preserved, empty lane = no invented color, stale reply
// or project edited during fetch = abandon, palette stays intact.
#include "MultiAceState.hpp"

#include <cctype>
#include <cstdint>
#include <string>
#include <vector>

namespace multiace {

// --- Address guard: LAN private + Tailscale only, read-only endpoints.
inline bool ipv4_private_or_tailscale(const std::string& host) {
    int part[4] = {0, 0, 0, 0};
    size_t pos = 0;
    for (int i = 0; i < 4; ++i) {
        size_t dot = (i < 3) ? host.find('.', pos) : std::string::npos;
        std::string seg = host.substr(pos, dot == std::string::npos
                                               ? std::string::npos
                                               : dot - pos);
        if (seg.empty() || seg.size() > 3) return false;
        for (char c : seg) if (!std::isdigit(static_cast<unsigned char>(c))) return false;
        part[i] = std::stoi(seg);
        if (part[i] > 255) return false;
        if (i < 3) {
            if (dot == std::string::npos) return false;
            pos = dot + 1;
        }
    }
    if (part[0] == 10) return true;                              // 10/8
    if (part[0] == 172 && part[1] >= 16 && part[1] <= 31) return true;
    if (part[0] == 192 && part[1] == 168) return true;
    if (part[0] == 100 && part[1] >= 64 && part[1] <= 127) return true; // Tailscale CGNAT
    if (part[0] == 127) return true;                             // loopback (dev)
    return false;
}

// Accepts "192.168.1.50", "100.x.y.z:7125", "printer.local",
// "name.tailnet.ts.net". Rejects public IPs, URLs with credentials,
// paths and anything that would send state reads off the home net.
inline bool printer_host_allowed(const std::string& raw) {
    std::string host = raw;
    size_t b = host.find_first_not_of(" \t");
    if (b == std::string::npos) return false;
    host = host.substr(b, host.find_last_not_of(" \t") - b + 1);
    if (host.find("://") != std::string::npos) return false;
    if (host.find_first_of("/@?# \t") != std::string::npos) return false;
    size_t colon = host.rfind(':');
    if (colon != std::string::npos) {
        std::string port = host.substr(colon + 1);
        if (port.empty() || port.size() > 5) return false;
        for (char c : port) if (!std::isdigit(static_cast<unsigned char>(c))) return false;
        int p = std::stoi(port);
        if (p < 1 || p > 65535) return false;
        host = host.substr(0, colon);
    }
    if (host.empty()) return false;
    bool numeric = true;
    for (char c : host) if (!std::isdigit(static_cast<unsigned char>(c)) && c != '.') numeric = false;
    if (numeric) return ipv4_private_or_tailscale(host);
    std::string low;
    for (char c : host) low += static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
    auto ends = [&](const char* suffix) {
        std::string s = suffix;
        return low.size() > s.size() && low.compare(low.size() - s.size(), s.size(), s) == 0;
    };
    return ends(".local") || ends(".ts.net") || ends(".lan") || ends(".home");
}

// Rev5 tab: normalize a user/preset printer address the same way the
// GUI always has (strip scheme, credentials and path), then build the
// stock MultiACE site URL. The page is the printer's own
// http://<host>/multiace/ (same origin as /multiace/api/state; the
// tablet app loads exactly origin + "/multiace/"). Empty when the
// LAN/Tailscale guard refuses the host: nothing is loaded then.
inline std::string normalize_printer_host(std::string host) {
    const size_t scheme = host.find("://");
    if (scheme != std::string::npos)
        host = host.substr(scheme + 3);
    const size_t at = host.rfind('@');
    if (at != std::string::npos)
        host = host.substr(at + 1);
    const size_t slash = host.find('/');
    if (slash != std::string::npos)
        host = host.substr(0, slash);
    const size_t b = host.find_first_not_of(" \t");
    if (b == std::string::npos)
        return std::string();
    return host.substr(b, host.find_last_not_of(" \t") - b + 1);
}

inline std::string multiace_page_url(const std::string& raw_host) {
    const std::string host = normalize_printer_host(raw_host);
    if (!printer_host_allowed(host))
        return std::string();
    return "http://" + host + "/multiace/";
}

inline constexpr const char* kStatePath = "/multiace/api/state";
inline constexpr const char* kLiveDataPath = "/multiace/api/preflight/livedata";
inline constexpr int kConnectTimeoutSec = 3;
inline constexpr int kTotalTimeoutSec = 6;
inline constexpr size_t kMaxStateBytes = 1024 * 1024;

// --- Palette merge plan -------------------------------------------------
struct PaletteRow {
    std::string stable_id; // multiace_lane_id, empty = outside ACE / manual
    std::optional<std::string> color;
    std::optional<std::string> material;
    bool manual = false;   // user-edited row: never overwritten by sync
};

struct SyncPlan {
    bool apply = false;
    std::string reason;                 // shown to user when not applying
    std::vector<PaletteRow> rows;       // full new palette when applying
    std::vector<int> old_to_new;        // remap for objects/paint, -1 = dropped
    int lane_count = 0;
};

// Generation ticket: fetch started at gen N; apply only if the project
// is still at gen N (not edited, no newer sync) when the reply lands.
struct SyncTicket {
    uint64_t generation = 0;
    bool still_valid(uint64_t current) const { return generation == current; }
};

inline SyncPlan plan_sync(const std::vector<PaletteRow>& current,
                          const ParsedState& state) {
    SyncPlan plan;
    plan.lane_count = static_cast<int>(state.lanes.size());
    if (state.lanes.empty()) {
        plan.reason = "Aucune voie ACE lisible : palette gardée telle quelle.";
        return plan;
    }
    // New palette: synced lanes first (Prepare order), then every
    // current row that is manual or outside the ACE, untouched.
    std::vector<int> lane_row(state.lanes.size(), -1);
    for (size_t i = 0; i < state.lanes.size(); ++i) {
        const Lane& lane = state.lanes[i];
        PaletteRow row;
        row.stable_id = lane.stable_id;
        row.color = lane.color;
        row.material = lane.material;
        // A manual row for the same lane keeps the user's identity.
        for (const auto& cur : current)
            if (cur.manual && cur.stable_id == lane.stable_id) row = cur;
        lane_row[i] = static_cast<int>(plan.rows.size());
        plan.rows.push_back(row);
    }
    std::vector<int> kept_row(current.size(), -1);
    for (size_t i = 0; i < current.size(); ++i) {
        const PaletteRow& cur = current[i];
        bool is_lane = false;
        for (const auto& lane : state.lanes)
            if (!cur.stable_id.empty() && cur.stable_id == lane.stable_id) is_lane = true;
        if (is_lane) continue; // represented by its lane row above
        kept_row[i] = static_cast<int>(plan.rows.size());
        plan.rows.push_back(cur); // manual / hors ACE : préservé
    }
    plan.old_to_new.assign(current.size(), -1);
    for (size_t i = 0; i < current.size(); ++i) {
        if (kept_row[i] >= 0) { plan.old_to_new[i] = kept_row[i]; continue; }
        for (size_t j = 0; j < state.lanes.size(); ++j)
            if (current[i].stable_id == state.lanes[j].stable_id)
                plan.old_to_new[i] = lane_row[j];
    }
    plan.apply = true;
    return plan;
}

// --- Rev4 Sync window (replaces stock Sync Filament Information) -----
// Fabrice 2026-12-29: source cards = only colors present/used on the
// object/plate (same slice-volume source as rev3, fallback all when
// unsliced), printer menus = spools present on the printer, every
// ACE lane / Head feeder. No absent color imposed.
//
// Match Mapping: palette count unchanged; each shown source row takes
// the chosen lane's real color/material/identity. Rows not shown
// (unused on this plate) stay byte-identical. One lane cannot be
// mapped twice (duplicate identity would corrupt later syncs), and
// an empty / colorless lane cannot be mapped (no invented color).
// assignment is full project size, -1 for rows not shown.
inline SyncPlan plan_match_mapping(const std::vector<PaletteRow>& current,
                                   const std::vector<size_t>& shown,
                                   const std::vector<Lane>& lanes,
                                   const std::vector<int>& assignment) {
    SyncPlan plan;
    plan.lane_count = static_cast<int>(lanes.size());
    if (lanes.empty()) {
        plan.reason = "Aucune voie lisible : palette gardée telle quelle.";
        return plan;
    }
    if (shown.empty() || assignment.size() != current.size()) {
        plan.reason = "Aucune couleur présente à associer : palette gardée telle quelle.";
        return plan;
    }
    plan.rows = current;
    plan.old_to_new.resize(current.size());
    for (size_t i = 0; i < current.size(); ++i)
        plan.old_to_new[i] = static_cast<int>(i);
    std::vector<bool> lane_taken(lanes.size(), false);
    for (size_t idx : shown) {
        if (idx >= current.size()) {
            plan.rows.clear();
            plan.reason = "Couleur source inconnue : palette gardée telle quelle.";
            return plan;
        }
        const int lane_idx = assignment[idx];
        if (lane_idx < 0 || lane_idx >= static_cast<int>(lanes.size())) {
            plan.rows.clear();
            plan.reason = "Choisis une bobine pour chaque couleur présente.";
            return plan;
        }
        if (lane_taken[lane_idx]) {
            plan.rows.clear();
            plan.reason = "La même bobine est choisie deux fois : "
                          "une bobine par couleur présente.";
            return plan;
        }
        lane_taken[lane_idx] = true;
        const Lane& lane = lanes[lane_idx];
        if (!lane.ready || !lane.color) {
            plan.rows.clear();
            plan.reason = "Bobine vide choisie : choisis une bobine présente.";
            return plan;
        }
        PaletteRow& row = plan.rows[idx];
        row.stable_id = lane.stable_id;
        row.color = lane.color;
        row.material = lane.material;
        row.manual = false;
    }
    plan.apply = true;
    return plan;
}

// Direct Override: palette becomes every lane present on the printer
// (Normal 4, Multi 4/8/12/16, Head 7/10/13/16 feeders included),
// manual / outside-ACE rows preserved after the lanes. Same proven
// plan as the MultiACE Sync button; kept as its own name so the two
// stock tabs keep their real, different meanings.
inline SyncPlan plan_direct_override(const std::vector<PaletteRow>& current,
                                     const ParsedState& state) {
    return plan_sync(current, state);
}

// --- Rev7 Sync routing (Fabrice 2026-12-29, real photos) ------------
// "Sans projet comme avant ça met toutes les couleurs synchronisées.
// Avec projet ça ouvre la fenêtre attribuée." So Sync never blocks:
//   * no prepared project (no object on any plate): direct sync, the
//     Prepare palette becomes every spool present on the printer for
//     the installation (Normal 4, Multi 4/8/12/16, Head 7/10/13/16),
//     no attribution window;
//   * prepared project (object on a plate + real project filaments):
//     the attribution window opens on the colors present.
// Default palette rows alone (empty project) never count as a project.
inline bool sync_project_prepared(size_t objects_on_plates,
                                  size_t project_filament_count) {
    return objects_on_plates > 0 && project_filament_count > 0;
}

// First plate the attribution window should show: the current plate
// when it holds objects, else the first plate that does (project
// prepared on another plate opens on its real plate). -1 = no project,
// direct sync route.
inline int first_prepared_plate(const std::vector<size_t>& objects_per_plate,
                                int current_plate) {
    if (current_plate >= 0 &&
        current_plate < static_cast<int>(objects_per_plate.size()) &&
        objects_per_plate[current_plate] > 0)
        return current_plate;
    for (size_t i = 0; i < objects_per_plate.size(); ++i)
        if (objects_per_plate[i] > 0)
            return static_cast<int>(i);
    return -1;
}

// Rev7 window fit (Fabrice 2026-12-29, laptop photo): with a project
// the Sync window worked but was cut off on his laptop screen. The
// window must always fit entirely inside the usable screen area
// (taskbar excluded), whatever the resolution / DPI scaling: size =
// desired size capped to client area minus a small margin, never
// larger than the client area itself. Tabs and the Sync Now / Cancel
// buttons live outside the scrolled middle, so they stay visible at
// any height; the card grid drops from 4 to 3 to 2 columns on narrow
// screens so nothing is cut sideways either. Unit-agnostic: the GUI
// passes wx coordinates (desired/margin/thresholds already DIP-scaled).
struct SyncWindowFit {
    int width = 0;
    int height = 0;
    int columns = 2;
};

inline SyncWindowFit sync_window_fit(int client_width, int client_height,
                                     int desired_width, int desired_height,
                                     int margin, int wide_threshold,
                                     int medium_threshold) {
    SyncWindowFit fit;
    const int avail_w = client_width > margin ? client_width - margin
                                              : client_width;
    const int avail_h = client_height > margin ? client_height - margin
                                               : client_height;
    fit.width = desired_width < avail_w ? desired_width : avail_w;
    fit.height = desired_height < avail_h ? desired_height : avail_h;
    if (fit.width < 0) fit.width = 0;
    if (fit.height < 0) fit.height = 0;
    fit.columns = fit.width >= wide_threshold ? 4
                  : fit.width >= medium_threshold ? 3 : 2;
    return fit;
}

} // namespace multiace
