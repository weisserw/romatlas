# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2, pass-002

[C1-NMI](../analysis/d2/check.txt) is resolved as Static Code. The seven [shadow jumps](source/game.asm#L18297) occupy the transfer position fixed by the NMI vector, the reset template and the width of [W0's indirect transfer](source/game.asm#L14299). W1–7 map effective PRG slots [4w..4w+3] before the latch store. Only W0 fetches the continuation during NMI. Nothing here establishes execution at $FFFF.

[C1-RTS](source/game.asm#L23432) remains the sole ambiguity, file $020066 in W4 [16..19], CPU $8056. The [stack and selector review](../analysis/redirect/r1-switch/review.md) shows how [LoadPopulation](source/game.asm#L23405) bypasses this byte before [TestProximity](source/game.asm#L23437). A return stub, spare byte or constant could fit. Investigate further if an independent return path, redundant epilogue convention or data consumer emerges. Forcing entry would only demonstrate opcode behavior.
Game-level names for some actor effects, transitions, stock and power-up variants remain uncertain. Slot columns and page-one buffers change role across scenes. Large art and sound blocks remain bounded by the source inventory. The table aliases name observed lookup bases or biased indices without claiming independent resource boundaries. In particular, W2:$83E1, W6:$892E and W7:$B46B have short non-code patterns but no confirmed direct consumer. The signed actor selector domain is still limited by the evidence in pass-001.

## Final editorial review

[Redirect comparisons](../analysis/redirect/r2-epilogue/review.md) found split-table selectors for the apparently extra returns in other windows. The W4 byte lacks an equivalent entry. A redundant epilogue and a spare byte remain plausible at $020066. The documented checks are exhausted on current evidence.
