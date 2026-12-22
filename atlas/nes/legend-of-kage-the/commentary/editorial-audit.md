# Pass 001 editorial review

Reviewed all 95 entries using the existing 629 reviewed units and targeted checks after [redirect r1](../analysis/redirect/r1/notes.md). The map, store and both frozen copies match. All source locations resolve to the named labels and unit ranges still partition the 49,168-byte input.

- Checked the [assembly](source/game.asm) for address-derived symbols and numeric branch or RAM operands. Replaced remaining stage comparisons, paired wall-buffer pointer bytes, script and combat gates with named operands.
- Corrected map and attribute descriptions against actual copy lengths and decoder endpoints. Documented the floor-four overread and shared forest spans. Kept the padding and column boundaries intact.
- Updated the rescue conditions, encounter strip counter, target gate, defeat quota, input handling and HUD bound. Removed stale uncertainty about decoder suffixes and selected pair indices. Shortened repetitive map descriptions.
- Updated the [inventory](review.json) with current label locations and corrected summaries. [Remaining uncertainties](uncertainties.md) concern interpretation, visibility and unassisted progression. No source ranges await review.

The [audit result](audit.json) records the editorial check and fresh reconstruction against the unchanged local input. This acceptance covers this image and source revision.
