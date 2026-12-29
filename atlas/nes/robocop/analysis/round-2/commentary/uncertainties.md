# Commentary uncertainties · pass-002

[Round 1 checks](../analysis/redirect/r1-layout/handoff.md#rejection-review) distinguish the following four single bytes from the two post-directory returns accepted in [pass-002](../analysis/d2/handoff.md). Each is $60. A spare exit and a separator both fit. File offsets include the iNES header.

* [$D51E](source/game.asm#L2765) follows the last FF in the shooting range sprite lists. No other part is needed. A matching sprite trailer elsewhere could clarify the boundary.
* [$14DC2](source/game.asm#L8566) follows the long branch via JMP. The reverse scroll reaches QueuePicture directly. Both use its return. A parallel long branch with a separately selected exit would help distinguish a redundant stub here.
* [$16BA6](source/game.asm#L12451) is beyond the complete ammo handler. The eight HUD entries select other targets. Nearby pairs of returns serve distinct slots.
* [$1C574](source/game.asm#L18921) follows the last address calculation exit. Both adjustment paths return without this byte. A separate entry contract or layout analogue is missing here and at the HUD boundary.

No current consumer explains the parser's zero or the byte before the vectors. No caller is established for the new wait entry or the two return stubs. See [prior commentary](../analysis/round-1/commentary/uncertainties.md) for continuing uncertainty about actor identities, short scene parameters, audio commands and mapper operations.

## Final editorial review

[Redirect 002](../analysis/redirect/r2-transfers/handoff.md) checked the four boundaries above, including the suggested analogues, synthetic dispatch returns and wrapped table offsets. No supported transfer or analogue distinguishes the alternatives. The notes describe remaining ambiguities, with no current actionable test.
