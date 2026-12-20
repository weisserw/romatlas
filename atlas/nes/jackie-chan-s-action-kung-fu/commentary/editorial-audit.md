# Final editorial review of pass-004

Retained the [pass-003 editorial findings](../analysis/round-3/commentary/editorial-audit.md). The [inventory comparison](../analysis/r4/comment.py) checked each carried range and its metadata, source locations, contiguous code units and named direct call targets. Both new records cover one byte each. No generated instructions, labels, assets or assembly boundaries changed.

Rechecked the [prior reference and frame comparisons](../analysis/redirect/r3-exits/review.md) against the [scroll cancellation](source/game.asm#L10914) and [sweep exit](source/game.asm#L14024). The cancellation paths bypass a possible pull with no local save. Each attack phase already jumps to the shared return. Neither byte has a distinguishing reference or repeated format. Both remain unlabeled with explicit Manual Data notes. [Structural ambiguity](uncertainties.md) remains despite map coverage.
