# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- Physical 0x24AB and 0x51B9 are single unresolved bytes. See source/game.asm
  lines 5709 and 8275. The first follows a jump back to date advancement
  and the second follows a complete sprite list. Both have the value of RTS.
  Redirect can test for independent dispatch contracts by comparing indirect
  destinations with the known stationary return in the card motion vectors.
  [Prior investigation](../analysis/investigation.md) already checked ordinary
  successors. No supported data or entry role yet.
- The largest CHR transfer stages a nominal 616 bytes plus a 256-byte overrun.
  The observed instruction sequence explains the extra page, but its intent is
  unclear. This does not extend the underlying layout boundaries.
- The optional three-sprite routine and parallel audio request helpers have
  mechanical descriptions. Ordinary callers remain unestablished for some.
  The clipped card path skips four bytes even though defaults permit shorter
  records. No claim that every combination can occur.

### Redirect resolution of the clipping question

[The record comparison](../analysis/redirect/r01-tail/review.md) found full
records for the only bouncing card. Stationary lists fit without clipping
at their initial drop. Both isolated bytes remain unresolved.

## Round 2

Pass-002 maps both singletons as Manual Data by user exception. Their
meaning and the choice between code and data remain unresolved. The
[dispatch and boundary checks](../analysis/redirect/r01-tail/review.md)
already addressed the question above. The source labels identify position
only. No execution or data consumer is implied. Other limitations carry
forward, including the nine zero bytes at LicenseTail (line 8955).
