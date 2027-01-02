# Round 2 uncertainties

All file ranges below are inclusive hex. Pair n uses [2n,2n+1,14,15] in physical 8 KiB PRG banks. Fixed code uses [unknown,unknown,14,15] until a lower pair is established. See the [pass review](../analysis/d2/review.md) and [earlier boundary checks](../analysis/redirect/r1/review.md).

The previous score-load question is resolved as a static contract only. No actual invocation at pair three $9869 is known. Each detached return needs an independent entry. Safe return padding remains an alternative to intended stubs. The static readings do not add gameplay coverage.

## Redirect

* C0F4 in pair three, source/game.asm:7559. Both ten-byte rows exhaust the transfer. A spare tile, marker or detached return still fits.
* 187BC–187BD in pair six, line 26592. Both target groups are bounded by the two-choice loop. Two adjacent returns are possible as are additional constants.
* 1E177 fixed, line 35657. Six individually accessed threshold bytes follow this byte. A second return after an existing return is possible, as is alignment.

The new post-jump controls rely on adjacent transfers absent here. A matched post-data or double-return example with the same neighboring structure and a supported entry would be useful. Replaying forced returns alone would leave the roles ambiguous. No new structural proposal. Calendar evidence is internal to existing code and data.

Carry forward the [earlier semantic limits](../analysis/round-1/commentary/uncertainties.md) on presentation boundaries, individual patterns, possible DMC material and game-facing names inferred from mechanics. The palette routines still use the same RAM as the schedule index in a different context. Do not propagate the calendar aliases into those routines. The packed literal zero-count wrap and unusual diagonal ranking shift remain porting cautions.
