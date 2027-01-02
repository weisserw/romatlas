# Pass 002 editorial acceptance

The review covers 536 physical regions and 1,765 units. Every unit points to a nearby definition in game.asm. Inline selectors and short data spans also have region-level descriptions. The round 1 review carries forward outside the changed ranges and their dependencies. See [reading locations](progress.md) and [structural decisions](../analysis/investigation.md#pass-002).

The coordinator followed the display stream from the inline return word through tag lengths, the end marker and the two skip budgets. Signed sprite clipping rejects a part before advancing the OAM cursor. The continue digits and choice indicator now use slot widths and individual OAM fields. Directory expansion accounts for the skewed row index and half tiles. The attribute merge selects a quadrant and preserves adjacent palettes. The IRQ path pushes the biased selector target above saved registers and restores the interrupted frame separately.

The symbol scan found no address suffixes requiring repair. Numeric indexed CMP operands like the one at ChoosePressureColor encode an overlapping instruction. The local entry name and explanation preserve that alternate reading. No pending naming or explanation issue was identified.

DetachedActorReturn remains a static inference from the actor calling convention and matching exit placements. Its caller is unknown. BeforeIrqBytes has no established fill purpose. [Open meanings](uncertainties.md) do not imply observed execution or natural progression. The [final redirect review](../analysis/redirect/r2-crosscheck/review.md) found no conflict requiring reclassification.

See [audit](audit.json) and [verification](verification.json) for the inventory and source digest.
