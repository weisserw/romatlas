# Round 2 uncertainties

R1-05 remains open in fixed bank 14, physical 1C32E–1C32F hex, CPU $C31E, slots [*,*,14,15]. [Restraint code](source/game.asm#L10495) skips this lone $60 on both paths. The ten comparable exits in the [review](../analysis/redirect/r1/review.md) all have a branch to the return. A leftover RTS and a spare byte remain plausible. Reconsider if a computed entry, duplicate exit or data layout distinguishes them. TryRestraintButton begins at $C31F.

The [eight additions](../analysis/progress.md) settle the four other structural questions. No local consumers are assumed for the copied bytes. [EdgePair](source/game.asm#L4151) resembles other pairs following handlers, but neither indexed access nor a pose schema is established. [LaunchProjectile](source/game.asm#L11576) tests only slot two. A busy slot reaches the limit immediately.

As in [round 1](../analysis/round-1/commentary/uncertainties.md), some move, actor and effect identities remain tentative. Shifted table bases and the final flight pose reaching into adjacent code remain interpretive limits.
