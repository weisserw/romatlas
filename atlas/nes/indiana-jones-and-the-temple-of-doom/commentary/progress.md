# Round 2 commentary for pass-002

The [maintained listing](source/game.asm) and [review](review.json) cover 1,274 regions and 1,784 units including fragments. All 19,224 instructions match code intervals. Six generic zero runs totaling 643 bytes have boundary notes and region reviews. No readability gaps or deferred ranges. Editorial audit was pending at round handoff.

Both frozen files changed. The [prior commentary](../analysis/round-1/commentary/) is intact. [Transfer](../analysis/transfer2.py) checked physical spans and unchanged evidence, then split the two scroll call sites and the bank three tail. All 23 former gaps now have instructions with entry notes. [Table work](../analysis/planes2.py) follows the plane and marker consumers. [Boundary checks](../analysis/checkcomment2.py) aligned source locations and CPU views with physical offsets across the listing.

ResumeObjectChain at line 1761 recovers the next record. ClearPadHistory at 3117 remains detached. TrapDummyUpdate at 12221 and TrapProtectedCleanup at 22722 now appear in the split dispatch columns. ScrollDownPlaneCall at 13194 selects RestorePlaneSelector at 20494. The five pointer sets start at line 19079 and MarkerTypes is at 25367. See [uncertainties](uncertainties.md) for limits on game meanings and reachability.

Fresh [verification](verification.json) was byte-identical after transfer and again after the table changes. [Reading copy](reading-after.asm) refreshed. No new runtime inputs or toolkit issues.

## Final editorial acceptance

[Findings and changes](editorial-audit.md) cover pass-002 across all current source. Room, inventory and throw constants clarified. No pending ranges or new dependencies. [Audit](audit.json) passed, rebuild byte-identical, reading copy refreshed.
