# Pass-002 limits

The user authorized generic Manual Data for six bytes with no established role. The [prior comparisons and entry checks](../analysis/redirect/r1-tail/handoff.md) still apply. Classification here establishes neither execution nor storage purpose. Offsets include the iNES header.

- $0077E, $19847, $1B477 and $1D455 ([source](source/game.asm) lines 1669, 17702, 20261 and 24005) follow jumps. Comparable returns elsewhere have independent branches. These four lack evidence distinguishing a return from a separator.
- $1B94F–$1B950 (line 21041) follow the nine-component hide loop and return. The lower phase bypasses both bytes. A hypothetical BMI to the comparison at physical $1B985 would skip the OAM write and latch load. No known caller supplies the required state.

The slot, phase and form descriptions express observed or static mechanics. Character identities, most effects and the original meaning of each selector are uncertain. Columns, positions, channel countdowns and scratch storage change roles by page. Screen aliases cover major overlaps. Small branch names can refer to one incoming edge even when other edges share the destination. Reset tail copies name the effective page-zero entry after the latch, independent of where the copy is stored.

Direct indexing, immediate pointer setup, repeated patterns and neighboring consumers informed the data labels, supplementing the checks in analysis/map1.py and analysis/check1.py. Subtable labels identify starts. Binary spans may include other records, unused tails or additional pattern groups. In particular, the exact partition of StageLayouts, DisplayRows, ScreenGraphics, the frame directories and AudioTables is uncertain. MirroredLayouts and SpacedRows have recognizable patterns but no firm selector assignment. Preserve their current structural treatment pending stronger evidence.

