# Round 1 limits and redirect questions

See [disassembly evidence](../analysis/investigation.md) for replay coverage and physical context. No new structural claim. All numbers below are physical hex offsets including the header.

- $0077E, $19847, $1B477, $1D455 ([source](source/game.asm) lines 1669, 17702, 20261, 24005). Each possible RTS follows an unconditional transfer. Check for analogous tails in sibling handlers and independently addressed returns, including stack-constructed targets. The signatures alone do not resolve padding.
- $1B94F–$1B950 (line 21041). The alternate form hides nine OAM components and returns. The lower phase branch already skips this pair to the three-count setup. A possible BMI would reach the comparison at $1B985. Check other actor templates for the same hide loop and following bytes, then test whether a caller can supply both the sign flag and the expected live A, X and Y there. No known predecessor establishes that contract.

The slot, phase and form descriptions express observed or static mechanics. Character identities, most effects and the original meaning of each selector are uncertain. Columns, positions, channel countdowns and scratch storage change roles by page. Screen aliases cover major overlaps. Small branch names can refer to one incoming edge even when other edges share the destination. Reset tail copies name the effective page-zero entry after the latch, independent of where the copy is stored.

Direct indexing, immediate pointer setup, repeated patterns and neighboring consumers informed the data labels, supplementing the checks in analysis/map1.py and analysis/check1.py. Subtable labels identify starts. Binary spans may include other records, unused tails or additional pattern groups. In particular, the exact partition of StageLayouts, DisplayRows, ScreenGraphics, the frame directories and AudioTables is uncertain. MirroredLayouts and SpacedRows have recognizable patterns but no firm selector assignment. Preserve their current structural treatment pending stronger evidence.

## Final disposition

[Redirect r1-tail](../analysis/redirect/r1-tail/handoff.md) found that comparable returns have incoming branches that the four candidate bytes lack. The proposed BMI skips the latch load and the OAM write. No independent path establishes the needed state. All five intervals remain unknown. The line references above reflect the final listing. The redirect report preserves earlier line numbers.
