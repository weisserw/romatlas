# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Three one-byte gaps remain. Physical $144E follows ShowLifeBonus and its unconditional marker jump. Physical $16AC follows DrawDiveShot and its unconditional sprite jump. Physical $20ED follows ActorsDone and its return. Each is $60 and the following code has its own entry. See [source](source/game.asm#L3716), [dive shot](source/game.asm#L4105) and [actor scan](source/game.asm#L5698). EmptyHook and ShotHook have real calls. These three have no equivalent caller established. Redirect can compare the local branch and tail-call contracts with those two called stubs and the neighboring shared returns before deciding whether the bytes have an independent role.

Several static helpers have uncertain callers, including drifter allocation and the alternate square handler. Motion and collision names describe observed instructions or static effects rather than species. Delivery, phase flags and loop behavior combine static paths with the limited [scenario evidence](../analysis/scenarios.json). Natural completion and all event variants remain untested.

Detour stream boundaries within AlternateColumns, unused palette tails, exact identities of every tune and individual CHR subjects remain open. The source describes how each collection is addressed and consumed. The world-slot exhaustion branch advances five bytes where successful creation advances six, and exhausted periodic allocation appears to enter mirrored RAM. These are static branch effects. Neither case establishes normal gameplay frequency.

## Final review

The [redirect checks](../analysis/redirect/r1-returns/review.md) found no independent entry or data use for the three bytes above after comparing all adjacent return cases. The phase-eight pickup and the timed four-target structure are separate. Patched tests confirmed a fifth-hit path and a final target clearing the gate, then a return to the blank columns before the loop. No natural completion or specific boss identity is inferred.
