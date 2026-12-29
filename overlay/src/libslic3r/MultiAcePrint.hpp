#pragma once
// Pure MultiACE direct-print planning for the durable Snapmaker Orca
// based slicer, step 2. No network, no GUI, no printer settings touched.
// Assignment covers every synced lane (ACE spools and, in Head mode,
// original feeders). Manual choices win, material first, exact color
// next (see assign_colors in MultiAceLanes.hpp).
#include "MultiAceLanes.hpp"

#include <algorithm>
#include <cctype>
#include <cmath>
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


// Rev3 (2026-12-29 real feedback): the print window shows only the
// filaments really used on the sliced plate in progress. One color on
// the object = one card; N colors = N cards. Source: the slice
// result's total volumes per extruder (model + support + wipe tower,
// as the original preview computes grams), so a painted color with a
// tiny volume still counts, and a support-only filament is shown too
// because it will really be extruded. Strictly positive volume only.
// Safe fallback: no usable slice data (empty map, all zero, indexes
// out of range) shows every project filament, never hides a used one.
struct UsedFilaments {
    std::vector<size_t> indices; // original project indexes, ascending
    bool from_slice = false;     // false = fallback, all shown
};

inline UsedFilaments used_filaments(
    const std::map<size_t, double>& volumes_per_extruder,
    size_t project_count) {
    UsedFilaments out;
    for (const auto& [idx, volume] : volumes_per_extruder) {
        if (idx < project_count && volume > 0.0)
            out.indices.push_back(idx);
    }
    if (!out.indices.empty()) {
        out.from_slice = true;
        return out;
    }
    for (size_t i = 0; i < project_count; ++i) out.indices.push_back(i);
    return out;
}

// Default assignment for the used filaments only, expanded back to a
// full project-size vector: unused filaments keep -1 (no spool), so
// original indexes never shift in the direct-launch job.
inline std::vector<int> default_assignment_used(
    const std::vector<ProjectColor>& project, const std::vector<Lane>& lanes,
    const std::vector<std::string>& palette_lane_ids,
    const std::vector<size_t>& used_indices) {
    std::vector<ProjectColor> sub_project;
    std::vector<std::string> sub_ids;
    for (size_t idx : used_indices) {
        sub_project.push_back(project[idx]);
        sub_ids.push_back(idx < palette_lane_ids.size()
                              ? palette_lane_ids[idx] : "");
    }
    const std::vector<int> sub =
        default_assignment(sub_project, lanes, sub_ids);
    std::vector<int> out(project.size(), -1);
    for (size_t k = 0; k < used_indices.size(); ++k)
        out[used_indices[k]] = sub[k];
    return out;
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


// Assignment check for the used filaments only: every used filament
// needs a distinct valid lane; unused filaments must stay -1 and can
// never collide with a chosen spool.
inline AssignmentCheck check_assignment_used(
    size_t project_count, const std::vector<Lane>& lanes,
    const std::vector<int>& assignment,
    const std::vector<size_t>& used_indices) {
    AssignmentCheck out;
    if (assignment.size() != project_count) {
        out.error = "attribution incomplète";
        return out;
    }
    std::vector<bool> is_used(project_count, false);
    for (size_t idx : used_indices) {
        if (idx >= project_count) {
            out.error = "filament utilisé inconnu";
            return out;
        }
        is_used[idx] = true;
    }
    std::vector<bool> lane_used(lanes.size(), false);
    for (size_t i = 0; i < project_count; ++i) {
        const int j = assignment[i];
        if (!is_used[i]) {
            if (j != -1) {
                out.error = "filament non utilisé attribué";
                return out;
            }
            continue;
        }
        if (j < 0 || j >= int(lanes.size())) {
            out.error = "voie choisie inconnue pour le filament " +
                        std::to_string(i + 1);
            return out;
        }
        if (lane_used[j]) {
            out.error = "la même bobine est choisie deux fois (" +
                        lane_label(lanes[j]) + ")";
            return out;
        }
        lane_used[j] = true;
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
    bool first = true;
    for (size_t i = 0; i < assignment.size(); ++i) {
        if (assignment[i] < 0) continue; // unused on this plate
        const Lane& lane = lanes[assignment[i]];
        if (!first) out += ",";
        first = false;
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


// Rev3 thumbnail recolor: remap pixels belonging to each used project
// filament color toward the chosen spool color, keeping shading via
// the luminance ratio. Transparent pixels (background) never change.
// A pixel matches a source color when source * shade predicts it
// closely; the closest source wins. Pure function on an RGBA buffer.
inline bool parse_hex_color(const std::string& hex, double rgb[3]) {
    if (hex.size() != 7 || hex[0] != '#') return false;
    auto nibble = [](char c) -> int {
        if (c >= '0' && c <= '9') return c - '0';
        if (c >= 'a' && c <= 'f') return c - 'a' + 10;
        if (c >= 'A' && c <= 'F') return c - 'A' + 10;
        return -1;
    };
    for (int k = 0; k < 3; ++k) {
        const int hi = nibble(hex[1 + 2 * k]);
        const int lo = nibble(hex[2 + 2 * k]);
        if (hi < 0 || lo < 0) return false;
        rgb[k] = hi * 16 + lo;
    }
    return true;
}

inline void recolor_rgba(std::vector<uint8_t>& rgba,
                         const std::vector<std::pair<std::string, std::string>>& from_to) {
    // Whole-object recolor (Fabrice 2026-12-29): every part of the
    // changed color takes the new color, shadows and highlights
    // included, not only the flat areas. Model per pixel:
    // pixel ~= a * source + b * white, where a is the shading and b
    // the specular/white mix. Least-squares fit of (a, b); the output
    // is a * target + b * white, so shading and highlights survive.
    // Requiring a >= 0.2 keeps the opaque plate/grid (a ~= 0, mostly
    // white term) untouched, and transparent background never changes.
    struct Pair { double from[3]; double to[3]; };
    std::vector<Pair> pairs;
    for (const auto& ft : from_to) {
        Pair pr;
        if (!parse_hex_color(ft.first, pr.from) ||
            !parse_hex_color(ft.second, pr.to))
            continue;
        pairs.push_back(pr);
    }
    if (pairs.empty()) return;
    for (size_t i = 0; i + 3 < rgba.size(); i += 4) {
        if (rgba[i + 3] < 16) continue; // transparent background
        const double px[3] = {double(rgba[i]), double(rgba[i + 1]),
                              double(rgba[i + 2])};
        int best = -1;
        double best_err = 1e18, best_a = 0.0, best_b = 0.0;
        for (size_t k = 0; k < pairs.size(); ++k) {
            const double* f = pairs[k].from;
            // Normal equations for [f, 1] basis.
            const double ff = f[0]*f[0] + f[1]*f[1] + f[2]*f[2];
            const double f1 = f[0] + f[1] + f[2];
            const double fp = f[0]*px[0] + f[1]*px[1] + f[2]*px[2];
            const double p1 = px[0] + px[1] + px[2];
            const double det = ff * 3.0 - f1 * f1;
            double a, b;
            if (det > 1.0) {
                a = (fp * 3.0 - f1 * p1) / det;
                b = (ff * p1 - f1 * fp) / det;
            } else {
                // Near-grey source: shading only, no white term.
                a = ff > 1.0 ? fp / ff : 0.0;
                b = 0.0;
            }
            if (a < 0.2 || a > 1.8 || b < -24.0 || b > 220.0) continue;
            double err = 0.0;
            for (int c = 0; c < 3; ++c) {
                const double d = px[c] - (a * f[c] + b);
                err += d * d;
            }
            err = std::sqrt(err);
            if (err < best_err) {
                best_err = err; best = int(k); best_a = a; best_b = b;
            }
        }
        if (best < 0 || best_err > 36.0) continue;
        for (int c = 0; c < 3; ++c) {
            const double v = best_a * pairs[best].to[c] + best_b;
            rgba[i + c] = uint8_t(std::max(0.0, std::min(255.0, v + 0.5)));
        }
    }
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
