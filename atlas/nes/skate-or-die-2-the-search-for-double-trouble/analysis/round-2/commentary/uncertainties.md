# Pass-002 uncertainties

Carry the [prior semantic limits](../analysis/round-1/commentary/uncertainties.md) on scratch reuse, poses, actor parameters, audio, packed data boundaries and duplicate selection. The [vector checks](../analysis/d2/review.txt) support specific entries. One level 0 target hits an operand, so treat other slots individually. The [earlier investigation](../analysis/redirect/r1-exits/handoff.md) addresses the HUD question and video repeat path. Its source line references belong to [round one](../analysis/round-1/commentary/source/game.asm).

## For redirect

Five physical bytes remain ambiguous, each $60. See [pass-002 context](../analysis/d2/handoff.md). Test the retained-return interpretation against exits in comparable routines with and without a skipped RTS. Separate evidence for an epilogue from actual selection. Avoid repeating unchanged vector searches.

* [0349E](source/game.asm#L5984) follows layout nine. Compare the other three arms, including the one that calls SelectLayout before setting height. Does any independent boundary support a common exit after only one of several tails?
* [04584](source/game.asm#L8304) follows StopVideoTrack. Compare return conventions for the commands sharing FinishVideoCommand, including neighboring PlayVideoTrack.
* [1EF42](source/game.asm#L22367) and [3EF42](source/game.asm#L32283) follow the same landing test. Compare other tests transferring to both StartFall and LeaveMatchedSurface. The two physical copies reflect one pattern.
* [16103](source/game.asm#L10464) follows a closed wait loop. A retained return here would need an explanation independent of a live subroutine stack. Compare other foreground loops entered directly from reset if there are suitable examples.
