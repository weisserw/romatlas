# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## C1 · D1-RTS

The bytes at physical 0x38139 and 0x3926E are outside the two backward jumps. See [the input loop](source/game.asm#L7840) and [the group loop](source/game.asm#L9704). Both loops already have in-loop returns and the next independently entered helpers start one byte after each gap. No fallthrough establishes the role of either byte. Redirect can compare these against the other jump/return pairs with incoming edges, distinguishing a redundant static epilogue from an independently used return or incidental data.

The main unresolved meanings are the precise scoring criteria and thresholds, some lesson option tags, the remaining boundaries inside mixed graphics and text blocks, and per-tile CHR screen assignments. Timing names refer to program counters or ticks. Piano serial and grading behavior are static readings without validation on a connected instrument. Shared scratch symbols describe a principal use. Different activities can reuse the same storage.
