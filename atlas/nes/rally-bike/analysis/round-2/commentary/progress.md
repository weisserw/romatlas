# Round 2 commentary · pass-002

Reviewed the header and all sixteen PRG banks. [Inventory](review.json) covers 614 entries and 808 unit slices across 131,088 bytes. No classified ranges deferred. The two [unknown bytes](uncertainties.md) remain unexplained structurally. Editorial audit pending.

Both frozen inputs changed. Preserved the [entire previous commentary](../analysis/round-1/commentary/) before preparation. [Integration checks](../analysis/commentary-2/integrate.py) matched the physical code spans and both generated instruction streams, checked all 9,714 instructions, 1,262 targets and 200 routine entries, and rebuilt source references at the new boundaries. Use the maintained source for future edits. The integration script is a historical record.

* R1-streams. All six pages now give counts and formats for quartets, colors, rows, repeats, palette commands and events. [Course1Events](source/game.asm#L1001) and [Course5Events](source/game.asm#L4617) end after 692 and 615 bytes. Twelve channel labels separate cues 6, 3 and [11](source/game.asm#L5256). The ending waits for the four music channels before GAME OVER.
* R1-parts. Separated [page-three patterns](source/game.asm#L4048), [page-six transfers](source/game.asm#L5237) and the nametable. Six symbolic pointer words link their sources. [PrepareParts](source/game.asm#L8270) keeps a byte stride across audio. The lap loader advances a tile at a time.
* R1-display remains blocked. No new redirect questions. [Disassembly evidence](../analysis/d2/handoff.md) and artificial capture provenance retained. No additional gameplay runs.

Both source batches rebuilt byte-identically. [Final verification](verification.json) and [reading copy](reading-after.asm) refreshed. No toolkit issues found in the [report](../analysis/toolkit-issues.md).
