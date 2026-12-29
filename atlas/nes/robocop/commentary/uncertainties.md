# Commentary uncertainties · pass-003

[Manual Data](../analysis/d3/handoff.md) records the user decision for four $60 bytes. Their meanings remain open. [Layout review](../analysis/redirect/r1-layout/handoff.md#rejection-review) and [transfer review](../analysis/redirect/r2-transfers/handoff.md) found no distinguishing analogue, dispatch return or wrapped table entry. No further test is pending. File offsets include the header.

* [$D51E](source/game.asm#L2765) follows the final FF in the shooting range sprite lists. A trailer and spare RTS both fit.
* [$14DC2](source/game.asm#L8566) follows a jump to QueuePicture. The reverse scroll reaches QueuePicture directly. Both use its return.
* [$16BA6](source/game.asm#L12451) follows the complete ammo handler. Nearby pairs of returns serve distinct HUD slots. None selects this byte.
* [$1C574](source/game.asm#L18921) follows the address calculation. Both adjustment paths already return.

For the last three bytes a separator and redundant RTS remain plausible. No new caller or consumer is implied. The parser zero, pre-vector byte, two directory return stubs and wait entry retain their [prior limitations](../analysis/round-2/commentary/uncertainties.md). See [earlier notes](../analysis/round-1/commentary/uncertainties.md) for actor identities, short scene parameters, audio commands and mapper operations.
