# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 current-source review complete

All 375 regions covering 131088 physical bytes are reviewed. The 237 distinct routine or data units are recorded in 468 physical slices in [review.json](review.json), with source lines checked against [game.asm](source/game.asm). All 5501 instructions across PRG 5, 6 and 7, plus the entire noncode inventory, were included. No deferred ranges or unknown bytes. The 631 code labels cover the direct branches, calls, vectors, sound commands and internal steps. CPU and hardware symbols distinguish variables, traffic records, reused scratch pointers, ROM read bases and mapper writes. Numeric literals remain for local arithmetic, bit operations, individual tile and PPU values.

The comments connect MeasureGate to note extension bytes, CheckLaneConflicts to per-slot traffic state and BuildRoadScroll to the raster IRQ. [Uncertainties and redirect checks](uncertainties.md) include the additional HUD transfer and ending palette. No classification changes. [Working notes](../analysis/c1/) document this baseline only. The maintained source is authoritative.

The first source batch verified. During alias refinement a duplicate scratch name produced a mismatch at physical 56683. Separating the two OAM pointers and checking for conflicting aliases fixed it. Fresh [verification](verification.json) matched all bytes, and the [reading copy](reading-after.asm) was refreshed afterward. Editorial audit remains pending for final acceptance.

## Round 1 · pass-001 final editorial acceptance

[Editorial review](editorial-audit.md) completed across the unchanged inventory. Corrected the segment flag alias, shared constants across clock, map, credit and bank operations, and clarified the old event index, delayed checkpoint, repeated HUD transfer and last card. [Redirect results](uncertainties.md) close both static questions. No pending regions, units or source gaps. The [official audit](audit.json) passed for 375 regions and 468 unit records. The fresh build matched all 131088 bytes and refreshed [reading-after.asm](reading-after.asm). Structural checkpoint unchanged.
