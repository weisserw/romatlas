# Final editorial review · pass-002-classified

The frozen state and exported map retain SHA-256 ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. This review reused the two completed source passes and checked the [redirect findings](../analysis/redirect/r2-seams/review.md) against the affected instructions and data. The [independent inventory check](../analysis/round2/check_commentary.py) matched every source location to the physical offset, including code continuations. All code units have labels. The 207 data and 24 text records without separate units are inline fields and messages documented with their callers. Padding and unresolved bytes retain individual scaffold notes.

## Corrections

* [ErasePriceLine](source/game.asm#L10793) starts at Y = 19 and counts through zero. WriteTile preserves Y on both the direct and queued paths. The routine issues twenty writes.
* [SpeciesOptions](source/game.asm#L1967) pairs direction masks 5 and 6 with IDs 7 and 5 and pointers $B618 and $B621. These identify Humanoid and Flapper. [Starting balances](source/game.asm#L12421), [event eligibility](source/game.asm#L15771) and both speech selectors now use consistent names. Four unused scratch aliases were removed.
* [ColonyModeData](source/game.asm#L12470) contains separate three-byte market speed and claim delay rows. Both have named operands and review units. The remaining 46 bytes have less certain grouping. Neither row selects the preceding byte.

## Limits retained

The [three unresolved boundaries](uncertainties.md) remain binary. The [seller pointer](source/game.asm#L10914) and [computer readiness flag](source/game.asm#L14006) show why a return-like byte or an isolated literal needs local evidence. The pause and cursor traces select the first returns. No indexed span or bank change established a role for their neighbors or the byte before the mode rows. The price index adjustment and visitor lock store remain static entries. The forced founder display reads into the following code and then waits without yielding. Natural reachability remains uncertain.

## Acceptance

The [final audit](audit.json) accepted 917 regions and 1,061 units. It verified the rebuilt ROM byte-for-byte and refreshed the [reading copy](reading-after.asm). The maintained source SHA-256 is b93e35afd7f08cd7e9123db4c0cd7f5954beaebb43ccb651642f9facfc4a58fb. Editorial review is complete. Structural classification remains incomplete at 131,085 of 131,088 bytes.
