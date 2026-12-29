# Unresolved meanings

Pass-002 records two one-byte Manual Data exceptions in fixed PRG bank 1. The user authorized generic data for both. Neither has a known independent entry or reader. Either could encode a spare RTS. Their meaning and code versus data distinction remain unresolved.

* [IsolatedAfterJump](source/game.asm#L5842) at file $25BA, CPU $A5AA, is skipped by the jump into sprite clipping.
* [IsolatedBetweenHelpers](source/game.asm#L7966) at file $348F, CPU $B47F, sits after a setter's return and before a separate facing helper.

The [round 1 review](../analysis/round-1/commentary/uncertainties.md) also leaves internal boundaries of mixed display resources, individual graphics and sound identities, gun response, power-up effects and callers of several motion entries uncertain. No new evidence changed those interpretations.
