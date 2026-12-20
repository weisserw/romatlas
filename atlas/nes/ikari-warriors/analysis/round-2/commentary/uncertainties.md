# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2

The [previous review](../analysis/round-1/commentary/uncertainties.md) raised six bank 9 gaps. The [exit comparisons](../analysis/redirect/r1-tail/handoff.md) and [independent checks](../analysis/p2/check.log) now support seven Static exits there. No new execution evidence. Natural presentation of the ending remains uncertain. Resetting the scroll shadow on the patched route made the message visible. The tank route also involved an edit. See [gameplay](../analysis/gameplay.md).

Two physical singletons remain in fixed slots [unknown,unknown,14,15]. At 1C8D8 ([source](source/game.asm#L10759)) the heading mask rules out a ninth pair for this consumer. At 1ECB4 ([source](source/game.asm#L15472)) the loop already returns and the next two words have explicit bases. For redirect, consider whether either has an independently supported exit convention or data boundary beyond the [prior fixed-slot checks](../analysis/redirect/r1-tail/handoff.md). Neither masked indexing nor duplicate opcode appearance alone settles this.

Actor state varies by handler, and names reflect operations where enemy identity is unclear. TrackDisplacedTarget compares X twice. The even sequence at 12788, signed runs at 1C5FD and byte at 1CFBA have uncertain uses. Internal image, stream and fill divisions remain approximate. See [gap inspection](../analysis/p1/gaps.py).
