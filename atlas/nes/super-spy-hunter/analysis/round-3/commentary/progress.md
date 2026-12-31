# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass-002 current-source readability complete

The map and state changed from [pass-001](../analysis/round-2/commentary/progress.md). Preserved that entire commentary tree before preparing this baseline. [Physical comparison](work/delta.py) found the same extent, type, view and evidence for 1,292 prior classified intervals. Only the three bytes at file 120146 changed role among them. The former gaps were split on the new boundaries. Reapplied the prior names and notes using the checked bank and CPU view, replaced the false call with destination data, revised callers and updated the two RAM capture descriptions. The new source has 27,092 PRG instructions and retains the seven local RAM views. This pass used the saved evidence with no new runtime scenarios.

[Review](review.json) covers all 1,574 intervals, including 1,216 code, 354 data and four explained unknowns, with 3,306 units. No classified-source backlog remains. Physical classification is 53,996 code bytes, 208,160 data bytes and four unknown bytes. See [redirect questions](uncertainties.md). The final editorial audit remains pending.

Representative checks use [reading copy](reading-after.asm) line numbers. Subtract two for [source](source/game.asm).

* 3830 shows mask-indexed corner response words and their PRG01 return. 12120–12142 checks exact button edges, retains progress while idle and applies the pause upgrade.
* 12880 tracks the segmented display through camera motion, raster changes, palette and hit processing. 18644–18714 follows a timed command through clock comparison, operand handling and a possible cursor restart. 19407 consumes its movement targets.
* 21784 explains paired spawns and the slot assumption. 24484 follows contact, world height, flashing and retirement. 31791 and 31939 follow guidance from a bounded target scan through signed product comparison, carry-dependent turning and page-aware movement.
* 39076 and 39103 trace selector carry through bank changes. 41172 explains the biased table base. 39246 shows the screen destination table after the exhaustive branch pair. 44115 begins the finale view, including the newly named palette call.

Batch rebuilds passed after resolving duplicate aliases and separating subpixel storage from vector table names. [Fresh verification](verification.json) is byte-identical to SHA-256 d3b9fa7664da5124b017ef4eb9c1f74504cb3243f66b5d1d24171e4f2bb1dc67. Reading copy refreshed and inspected. Both frozen baselines match the current files. [Toolkit report](../analysis/toolkit-issues.md) unchanged, one missing feature NES-01 with local RAM view workaround and no blockers. Local helpers in work/ are specific to this baseline and the preserved pass-001 comparison.

## Pass-002 final editorial acceptance

[Findings](editorial-audit.md) include alignment of tile and collision groups, carry in the returning enemy draw path, and qualified statements about four unknown bytes. Reviewed the refreshed [reading copy](reading-after.asm) at 6441, 6766 and 22540–22554. No remaining classified-source backlog. [Fresh verification](verification.json) and [final audit](audit.json) both passed with byte-identical ROM SHA-256 d3b9fa7664da5124b017ef4eb9c1f74504cb3243f66b5d1d24171e4f2bb1dc67. Audit refreshed the reading copy and accepted all 1,574 regions and 3,306 units. [Redirect decision](../analysis/redirect/r2/review.md) leaves the structural outcome terminal incomplete.
