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

    std::puts("test_multiace_sync OK");
    return 0;
}
