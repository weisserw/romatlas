# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

[Independent review](../analysis/d2/handoff.md) resolved the two structural questions under MMC1 [0,1,14,15]. Both remain static inferences. No new runtime samples.

* R1-MOTION, PRG 0 file $176F–1771 at CPU $975F. [FastMotionTail](source/game.asm#L3366) agrees with both calls from DoubleStep. BurstDone returns above the transfer and the type-eight word enters below it. An actual incoming edge remains unconfirmed.
* R1-COLORS, PRG 1 file $3AF4–3AF6 at CPU $BAE4. The [duplicate suffix](source/game.asm#L7750) follows the complete fill and precedes a separate 1,241-byte CHR match. A conditional store loop would require a distinct sign, count and color contract. Neither reset route supports that interface. Its origin remains uncertain.

The [earlier review](../analysis/round-1/commentary/uncertainties.md) still applies to slot-specific field meanings, OAM overflow, sound timing, external hardware and the interior boundaries of mixed data. A free slot is assumed when burst code immediately uses the clone result. The ordinary availability of that slot has not been established. No new classification question emerged.
