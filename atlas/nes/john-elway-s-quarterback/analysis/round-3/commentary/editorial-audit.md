# Final editorial review · pass-002

Compared the frozen inputs with the current map and state. Reused the
[earlier round](../analysis/round-1/commentary/progress.md) and
[pre-acceptance review](../analysis/round-2/commentary/progress.md).
Checked source openings, direct calls, vector destinations, nested
structures, branch names and numeric operands. The [inventory check](../analysis/c2finalcheck.py)
matches prose to source lines and checks contiguous coverage of all 65,552 bytes.
The 464 entries now contain 747 records for 556 distinct units.

- The [scene table](source/game.asm#L428) and team override table had
  null words rendered as the RAM signature. Both now use NullHandler.
- Separated six vector destinations from enclosing routines, including
  [touchback placement](source/game.asm#L4536) and [tracking](source/game.asm#L6097).
  Added individual descriptions for 38 nested structures, including
  [motion coefficients](source/game.asm#L7731) and [sprite pointers](source/game.asm#L11328).
  A table and its following records may share a span where only the
  enclosing boundary is established.
- Distinguished slot masks, control inhibition, button bits and state
  comparisons. Reviewed branch paths around tackles, possession changes
  and both field ends. [Velocity](source/game.asm#L10601) uses named
  quadrant constants. Remaining numeric label suffixes identify bit
  positions or CHR banks.
- Clarified the snap input and the landing, tracking and projection
  calculations. The [remaining uncertainties](uncertainties.md)
  distinguish static interpretations from observed behavior.

The [sprite gap](source/game.asm#L11261) remains unknown at file $726F.
The [rejection review](../analysis/redirect/r2/handoff.md) found no
discriminating entry or data pattern. Editorial review covers the
explanation of this byte. Structural coverage remains 65,551 of 65,552.

[Audit](audit.json) passed. The included [verification](verification.json)
rebuilt byte-identically, SHA-256
740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e.
The [reading copy](reading-after.asm) was refreshed.
