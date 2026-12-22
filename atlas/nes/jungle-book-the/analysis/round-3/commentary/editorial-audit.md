# Final editorial review of pass-002

The [inventory](review.json) includes 2,212 classified regions plus the single reviewed unknown. Its 2,336 unit records split 618 code names and 207 data or text names across physical boundaries. All names resolve to source definitions. Checked for numeric memory references and address-derived definitions across the assembly and operand include. Retained established slot numbers, dimensions and offsets. Reviewed representative branch destinations, the spawn and actor transfer mechanism, meter rollover and the interrupt and input boundary. Earlier review credit carries forward as recorded in [progress](progress.md).

Corrected ChooseIntermissionExit and both corresponding review summaries. StartIntermission wraps the next index to zero after stage index nine. That zero bypasses CheckBonusRoute and selects stage $0A and scene step $11. It does not identify a first-stage intermission.

The [remaining ambiguity](../analysis/redirect/r2/report.md) has an explicit source note. [Uncertainties](uncertainties.md) also describes the limits of the gameplay and table interpretations. The [audit](audit.json) accepted all entries and verified the [source](source/game.asm) byte for byte. The [reading copy](reading-after.asm) includes the corrected explanation and expanded operand definitions.
