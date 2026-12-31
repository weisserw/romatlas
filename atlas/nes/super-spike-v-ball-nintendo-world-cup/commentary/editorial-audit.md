# Pass-002 editorial review

The [second redirect](../analysis/redirect/r2-edges/notes.md) found no new
structural interval. Kept its [pre-edit source and verification](../analysis/round-2/pre-editorial/)
and reused the reviewed units. Checked all unit names against definitions,
region and unit source references against the local listing, and symbol
definitions in the assembly and include for address tags. The numeric
suffixes that remain express tests, masks, slots or counts. Checked the
unlabeled service jumps and added [SEnterDivideByte](source/game.asm#L49316)
with its 28/29 window contract. All current review locations still point
to the same line numbers. The physical scaffold and phase-1 evidence remain
unchanged.

## Findings and repairs

* [Clock](source/game.asm#L32079). Minutes OR seconds reaches STimeRemaining
  even when seconds are zero. Only 00:00 enters the terminal subcounter
  path. Separated field gating, packed borrow, display refresh and sound
  cues. Reviewed the [field loop](source/game.asm#L54128) against this test.
* Read composite branch operands and checked where stores, loads and flag
  restores separate a test from its branch. Both [word](source/game.asm#L25460)
  and [wide](source/game.asm#L25530) division check the full divisor. The
  [column](source/game.asm#L49718) and [row](source/game.asm#L50111)
  streaming paths test both bytes of the displacement. Corrected these and
  related sign, borrow, quotient, visibility and state transitions in both games.
* In [soccer](source/game.asm#L47777) and [volleyball](source/game.asm#L24987),
  the subtraction carry survives loading the angular bias. When row dominates,
  comparing three against the low difference keeps the bias for differences
  through three. Corrected the reversed description. Checked the horizontal
  case and the separate interpolation entry.
* Replaced misleading scratch names in the team planner, impact display,
  signed [stick reader](source/game.asm#L18866), [sprite expansion](source/game.asm#L22552)
  and [map row divider](source/game.asm#L50764). Local aliases at the end
  of the assembly preserve the prior reading-copy line references.
* [Query four](source/game.asm#L40182) runs for either result of the pressure
  test. Its biased action table is bounded by the independently reviewed
  rows. Rechecked [overlap calls](source/game.asm#L17117), [selector
  payload](source/game.asm#L56673) and [guard](source/game.asm#L50513)
  against the redirect evidence. Retained the explicit TAY alias, lack of
  guard observations and the unknown return from calls into fixed fill.

Reviewed the named complex paths in [progress](progress.md), including
flight arithmetic, state and class dispatch, and transfer budgeting. No
pending source or inventory repairs. [Interpretation limits](uncertainties.md)
remain. [Final audit result](audit.json) covers inventory and byte fidelity.
