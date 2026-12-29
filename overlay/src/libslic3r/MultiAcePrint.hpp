#pragma once
// Pure MultiACE direct-print planning for the durable Snapmaker Orca
// based slicer, step 2. No network, no GUI, no printer settings touched.
// Assignment covers every synced lane (ACE spools and, in Head mode,
// original feeders). Manual choices win, material first, exact color
// next (see assign_colors in MultiAceLanes.hpp).
#include "MultiAceLanes.hpp"

#include <cctype>
#include <cstdint>
#include <map>
#include <optional>
#include <string>
#include <vector>

namespace multiace {

struct PrintOptions {
    bool bed_leveling = false; // Nivellement, off by default, remembered
    bool dynamic_flow = false; // Dynamic flow, off by default, remembered
    bool timelapse = false;    // Timelapse, off by default, remembered
    bool any() const { return bed_leveling || dynamic_flow || timelapse; }
};

// Body for POST /multiace/api/preflight/prefs (same keys as the proven
// Pro path). Refusal by the printer must cancel the launch.
inline std::string prefs_json(const PrintOptions& o) {
    auto b = [](bool v) { return v ? "true" : "false"; };
    return std::string("{\"bed_mesh\":") + b(o.bed_leveling) +
           ",\"camera\":" + b(o.timelapse) +
           ",\"flow_cal\":" + b(o.dynamic_flow) + "}";
}

inline std::string lane_label(const Lane& lane) {
    std::string out;
    if (lane.kind == LaneKind::Ace)
        out = "ACE " + std::to_string(lane.unit + 1) + " · " +
              std::to_string(lane.slot + 1);
    else
        out = "Feeder T" + std::to_string(lane.head + 1);
    if (lane.material) out += " · " + *lane.material;
    if (lane.color) out += " · " + *lane.color;
    else out += " · couleur inconnue";
    if (!lane.ready) out += " (vide)";
    return out;
}

// Displayed printer name: a Snapmaker U1 is never shown as "Artisan"
// (stale device name seen in the direct-print window, build 37).
inline std::string printer_display_name(const std::string& model,
                                        const std::string& device_name) {
    auto contains = [](std::string s, const std::string& needle) {
        for (char& c : s) c = char(std::tolower((unsigned char)c));
        return s.find(needle) != std::string::npos;
    };
    if (contains(model, "snapmaker") && contains(model, "u1"))
        return "Snapmaker U1";
    return device_name.empty() ? model : device_name;
}

// Stable-id suffix ("ACE:0:2" / "EXTERNAL:1"), host-independent so a
// project synced on one address still matches its lanes on another.
inline std::string lane_id_suffix(const std::string& stable_id) {
    const size_t bar = stable_id.rfind('|');
    return bar == std::string::npos ? stable_id : stable_id.substr(bar + 1);
}

// Default assignment: lanes already synced into the palette rows are
// manual choices and win; the rest is optimized over all lanes.
inline std::vector<int> default_assignment(
    const std::vector<ProjectColor>& project, const std::vector<Lane>& lanes,
    const std::vector<std::string>& palette_lane_ids) {
    std::map<int, int> manual;
    std::vector<bool> used(lanes.size(), false);
    for (size_t i = 0; i < project.size() && i < palette_lane_ids.size(); ++i) {
        if (palette_lane_ids[i].empty()) continue;
        const std::string want = lane_id_suffix(palette_lane_ids[i]);
        for (size_t j = 0; j < lanes.size(); ++j) {
            if (!used[j] && lane_id_suffix(lanes[j].stable_id) == want) {
                manual[int(i)] = int(j);
                used[j] = true;
                break;
            }
        }
    }
    return assign_colors(project, lanes, manual);
}

struct AssignmentCheck {
    bool ok = false;
    std::string error;
    std::vector<int> empty_lanes; // project indexes on a not-ready lane
};

inline AssignmentCheck check_assignment(size_t project_count,
                                        const std::vector<Lane>& lanes,
                                        const std::vector<int>& assignment) {
    AssignmentCheck out;
    if (assignment.size() != project_count) {
        out.error = "attribution incomplète";
        return out;
    }
    std::vector<bool> used(lanes.size(), false);
    for (size_t i = 0; i < assignment.size(); ++i) {
        const int j = assignment[i];
        if (j < 0 || j >= int(lanes.size())) {
            out.error = "voie choisie inconnue pour le filament " +
                        std::to_string(i + 1);
            return out;
        }
        if (used[j]) {
            out.error = "la même bobine est choisie deux fois (" +
                        lane_label(lanes[j]) + ")";
            return out;
        }
        used[j] = true;
        if (!lanes[j].ready) out.empty_lanes.push_back(int(i));
    }
    out.ok = true;
    return out;
}

// Forced-spool mapping in the printer code's own terms, as the proven
// Pro direct path builds it: Multi {t: ace*4+slot}; Head/Normal keep
// the exact lane descriptor so a feeder target is never confused with
// an ACE spool. This is the plan handed to the preparation step; it is
// not, by itself, a launch.
inline std::string forced_plan_json(Mode mode, const std::vector<Lane>& lanes,
                                    const std::vector<int>& assignment) {
    std::string out = "{\"mode\":\"";
    out += mode == Mode::Head ? "head" : mode == Mode::Multi ? "multi" : "normal";
    out += "\",\"forced\":{";
    for (size_t i = 0; i < assignment.size(); ++i) {
        const Lane& lane = lanes[assignment[i]];
        if (i) out += ",";
        out += "\"" + std::to_string(i) + "\":";
        if (mode == Mode::Multi && lane.kind == LaneKind::Ace)
            out += std::to_string(lane.unit * kSlotsPerAce + lane.slot);
        else if (lane.kind == LaneKind::Ace)
            out += "{\"kind\":\"ace\",\"ace\":" + std::to_string(lane.unit) +
                   ",\"slot\":" + std::to_string(lane.slot) +
                   ",\"head\":" + std::to_string(lane.head) + "}";
        else
            out += "{\"kind\":\"pin\",\"head\":" + std::to_string(lane.head) + "}";
    }
    out += "}}";
    return out;
}

inline std::string sanitize_upload_name(std::string name) {
    for (char& c : name) {
        const unsigned char u = (unsigned char)c;
        if (u < 0x20 || c == '"' || c == '\\' || c == '/') c = '_';
    }
    if (name.size() > 180) name = name.substr(name.size() - 180);
    if (name.empty()) name = "multiace.gcode";
    return name;
}

// Largest valid PNG thumbnail block from a G-code header, as bytes.
// Declared base64 length and PNG dimensions must match the announced
// size, exactly as the proven build 35/39 .ufp fix requires; the
// Moonraker of the U1 looks for /Metadata/thumbnail.png inside a .ufp.
inline std::optional<std::vector<uint8_t>> thumbnail_png_from_gcode_head(
    const std::string& head) {
    auto b64val = [](char c) -> int {
        if (c >= 'A' && c <= 'Z') return c - 'A';
        if (c >= 'a' && c <= 'z') return c - 'a' + 26;
        if (c >= '0' && c <= '9') return c - '0' + 52;
        if (c == '+') return 62;
        if (c == '/') return 63;
        return -1;
    };
    std::optional<std::vector<uint8_t>> best;
    size_t best_area = 0;
    const std::string begin = "; thumbnail begin ";
    size_t pos = 0;
    while ((pos = head.find(begin, pos)) != std::string::npos) {
        size_t p = pos + begin.size();
        auto number = [&]() -> long {
            long v = 0; bool any = false;
            while (p < head.size() && std::isdigit((unsigned char)head[p])) {
                v = v * 10 + (head[p++] - '0'); any = true;
            }
            return any ? v : -1;
        };
        const long w = number();
        if (p >= head.size() || head[p] != 'x') { pos = p; continue; }
        ++p;
        const long h = number();
        if (p >= head.size() || head[p] != ' ') { pos = p; continue; }
        ++p;
        const long declared = number();
        const size_t line_end = head.find('\n', p);
        if (w <= 0 || h <= 0 || declared <= 0 || line_end == std::string::npos) {
            pos = p; continue;
        }
        std::string payload;
        size_t q = line_end + 1;
        bool closed = false;
        while (q < head.size()) {
            const size_t eol = head.find('\n', q);
            if (eol == std::string::npos) break;
            std::string line = head.substr(q, eol - q);
            if (!line.empty() && line.back() == '\r') line.pop_back();
            q = eol + 1;
            if (line.rfind("; thumbnail end", 0) == 0) { closed = true; break; }
            if (line.rfind("; ", 0) != 0) break;
            payload += line.substr(2);
        }
        pos = q;
        if (!closed || long(payload.size()) != declared) continue;
        std::vector<uint8_t> data;
        int acc = 0, bits = 0; bool bad = false;
        for (char c : payload) {
            if (c == '=') break;
            const int v = b64val(c);
            if (v < 0) { bad = true; break; }
            acc = (acc << 6) | v; bits += 6;
            if (bits >= 8) { bits -= 8; data.push_back(uint8_t((acc >> bits) & 0xFF)); }
        }
        if (bad || data.size() < 24) continue;
        static const uint8_t png_sig[8] = {0x89, 'P', 'N', 'G', 0x0D, 0x0A, 0x1A, 0x0A};
        bool sig = true;
        for (int i = 0; i < 8; ++i) sig = sig && data[i] == png_sig[i];
        auto be32 = [&](size_t at) {
            return (uint32_t(data[at]) << 24) | (uint32_t(data[at + 1]) << 16) |
                   (uint32_t(data[at + 2]) << 8) | uint32_t(data[at + 3]);
        };
        if (!sig || be32(16) != uint32_t(w) || be32(20) != uint32_t(h)) continue;
        if (size_t(w) * size_t(h) > best_area) {
            best_area = size_t(w) * size_t(h);
            best = std::move(data);
        }
    }
    return best;
}

inline const char* kUfpModelEntry = "/3D/model.gcode";
inline const char* kUfpThumbnailEntry = "/Metadata/thumbnail.png";

} // namespace multiace
