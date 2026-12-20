# Pass-002 commentary

Current-source readability complete. [Inventory](review.json) covers all 1,253 physical regions with 899 distinct names across 1,664 unit records and 19,268 instructions. All 32 CHR banks retain review. The map classifies 393,231 of 393,232 bytes. No classified range deferred. [C2-MASK](uncertainties.md) covers the sole unknown. Final editorial audit pending.

The entire [prior pass](../analysis/round-1/commentary/) is preserved. Compared frozen assembly, assets and physical boundaries and retained reviews with matching bank views and evidence. [Round-specific edits](../analysis/r2/carry.py) update nine changed ranges, the remaining unknown and dependencies. [Source](source/game.asm) explains BRK overlap on inventory exhaustion, bypassed effect setup, return stubs, the displaced pulse tail, debug stack, story messages and demo credits. Additional helper notes cover packed fields, list contracts, room and task indices, timers and display calls.

Fresh [verification](verification.json) byte identical, SHA-256 281eacacd2ccf00498047b66a27abb3b74704d54070fe93faf82191fdb023d4c. [Reading copy](reading-after.asm) refreshed. [Toolkit issues](../analysis/toolkit-issues.md) unchanged.
