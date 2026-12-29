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

} // namespace multiace
