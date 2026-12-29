// Offline tests: address guard + transactional palette merge.
#include "../overlay/src/libslic3r/MultiAceSync.hpp"

#include <cassert>
#include <cstdio>

using namespace multiace;

static ParsedState multi8() {
    ParsedState s;
    s.mode = Mode::Multi;
    s.has_ace = true;
    for (int unit = 0; unit < 2; ++unit)
        for (int slot = 0; slot < 4; ++slot) {
            Lane lane;
            lane.kind = LaneKind::Ace;
            lane.unit = unit; lane.slot = slot; lane.head = slot;
            lane.color = "#112233";
            lane.material = "PLA";
            lane.ready = true;
            lane.stable_id = "U1|ACE:" + std::to_string(unit) + ":" + std::to_string(slot);
            s.lanes.push_back(lane);
        }
    return s;
}

int main() {
    // Address guard: home LAN + Tailscale yes, public no.
    assert(printer_host_allowed("192.168.1.50"));
    assert(printer_host_allowed("192.168.1.50:7125"));
    assert(printer_host_allowed("10.0.0.9"));
    assert(printer_host_allowed("172.20.1.2"));
    assert(printer_host_allowed("100.101.102.103"));       // Tailscale
    assert(printer_host_allowed("u1.local"));
    assert(printer_host_allowed("u1.tail1234.ts.net"));
    assert(!printer_host_allowed("8.8.8.8"));
    assert(!printer_host_allowed("172.32.0.1"));
    assert(!printer_host_allowed("http://192.168.1.50"));
    assert(!printer_host_allowed("user@192.168.1.50"));
    assert(!printer_host_allowed("192.168.1.50/path"));
    assert(!printer_host_allowed("example.com"));
    assert(!printer_host_allowed(""));
    // Rev5 MultiACE tab URL: stock page on the printer origin only.
    assert(multiace_page_url("192.168.1.50") == "http://192.168.1.50/multiace/");
    assert(multiace_page_url("http://100.101.102.103/") == "http://100.101.102.103/multiace/");
    assert(multiace_page_url("u1.local:7125") == "http://u1.local:7125/multiace/");
    assert(multiace_page_url("8.8.8.8").empty());
    assert(multiace_page_url("example.com").empty());
    assert(multiace_page_url("").empty());
    assert(normalize_printer_host(" http://user@192.168.1.50/multiace/ ") == "192.168.1.50");

    // Merge: 8 lanes + 1 hors-ACE project filament preserved (Fabrice 9).
    std::vector<PaletteRow> current = {
        {"", "#FF0000", "PLA", false},                 // hors ACE
        {"U1|ACE:0:0", "#000000", "PETG", true},       // manual lane row
    };
    SyncPlan plan = plan_sync(current, multi8());
    assert(plan.apply && plan.lane_count == 8);
    assert(plan.rows.size() == 9);
    assert(plan.rows[0].color == std::optional<std::string>("#000000")); // manual wins
    assert(plan.rows[8].color == std::optional<std::string>("#FF0000")); // hors ACE kept
    assert(plan.old_to_new[0] == 8 && plan.old_to_new[1] == 0);

    // Empty state: palette untouched.
    ParsedState empty;
    SyncPlan refused = plan_sync(current, empty);
    assert(!refused.apply && refused.rows.empty());

    // Stale ticket refused.
    SyncTicket ticket{7};
    assert(ticket.still_valid(7) && !ticket.still_valid(8));

    // Rev4 Match Mapping: only colors present on the plate are shown
    // (3 of an 8-row project), menus offer all 8 lanes, unused rows
    // stay byte-identical, count unchanged.
    {
        ParsedState state = multi8();
        for (size_t i = 0; i < state.lanes.size(); ++i)
            state.lanes[i].color = "#10000" + std::to_string(i);
        std::vector<PaletteRow> project(8, {"", "#ABCDEF", "PLA", false});
        std::vector<int> assignment(8, -1);
        assignment[1] = 6; // ACE 2 slot 3
        assignment[3] = 0;
        assignment[5] = 7;
        SyncPlan match = plan_match_mapping(project, {1, 3, 5},
                                            state.lanes, assignment);
        assert(match.apply && match.rows.size() == 8);
        assert(match.rows[1].color == std::optional<std::string>("#100006"));
        assert(match.rows[1].stable_id == "U1|ACE:1:2");
        assert(match.rows[3].stable_id == "U1|ACE:0:0");
        assert(match.rows[5].stable_id == "U1|ACE:1:3");
        assert(match.rows[0].color == std::optional<std::string>("#ABCDEF"));
        assert(match.rows[2].stable_id.empty());
        for (size_t i = 0; i < 8; ++i)
            assert(match.old_to_new[i] == static_cast<int>(i));

        // Same lane twice refused; empty lane refused; missing refused.
        assignment[3] = 6;
        assert(!plan_match_mapping(project, {1, 3, 5},
                                   state.lanes, assignment).apply);
        assignment[3] = 0;
        state.lanes[7].ready = false;
        state.lanes[7].color.reset();
        assert(!plan_match_mapping(project, {1, 3, 5},
                                   state.lanes, assignment).apply);
        assignment[5] = -1;
        assert(!plan_match_mapping(project, {1, 3, 5},
                                   state.lanes, assignment).apply);
    }

    // Rev4 Direct Override: all present lanes, Head feeders included
    // (1 ACE Head = 7), hors-ACE row preserved after the lanes.
    {
        ParsedState head;
        head.mode = Mode::Head;
        head.has_ace = true;
        for (int slot = 0; slot < 4; ++slot) {
            Lane lane;
            lane.kind = LaneKind::Ace; lane.unit = 0; lane.slot = slot;
            lane.head = 0; lane.color = "#223344"; lane.material = "PLA";
            lane.ready = true;
            lane.stable_id = "U1|ACE:0:" + std::to_string(slot);
            head.lanes.push_back(lane);
        }
        for (int h = 1; h < 4; ++h) {
            Lane lane;
            lane.kind = LaneKind::External; lane.head = h;
            lane.color = "#445566"; lane.material = "PETG";
            lane.ready = true;
            lane.stable_id = "U1|EXTERNAL:" + std::to_string(h);
            head.lanes.push_back(lane);
        }
        std::vector<PaletteRow> project = {{"", "#FF0000", "PLA", false}};
        SyncPlan direct = plan_direct_override(project, head);
        assert(direct.apply && direct.lane_count == 7);
        assert(direct.rows.size() == 8);
        assert(direct.rows[4].stable_id == "U1|EXTERNAL:1");
        assert(direct.rows[7].color == std::optional<std::string>("#FF0000"));
    }

    std::puts("test_multiace_sync OK");
    return 0;
}
