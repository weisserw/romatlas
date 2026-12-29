# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* File $25BA, CPU $A5AA, fixed bank 1. [IsolatedAfterJump](source/game.asm#L5842) is skipped even when the OAM length overflows. The destination at $A5AB clips the next page. Compare the other forced jumps at sprite loop boundaries and any genuine standalone return stubs to test whether this supports a redundant exit.
* File $348F, CPU $B47F, same bank. [IsolatedBetweenHelpers](source/game.asm#L7966) follows a completed setter. Compare the motion dispatcher's actual idle exits with unused adjacent helpers. The setter and following facing helper both close independently. Neither question is settled by a legal RTS encoding.
* The mixed display resources include known script, animation, palette and map consumers. Traversal conventions come from the readers. Exact internal boundaries and the identity of all figures and sounds remain open. The power-up meanings and gun response follow static flag tests, without live sensor confirmation. Several short motion entries have no established caller.
