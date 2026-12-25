# Pass-003 uncertainties

[C1](../analysis/round-1/commentary/uncertainties.md) resolved structurally by R1-A and R1-B. [RequestPhaseActor](source/game.asm#L15332) passes [PhaseActorSpawn](source/game.asm#L15391) to [SpawnActor](source/game.asm#L14629). The [paired artificial test](../analysis/redirect/r1-fixed/review.md) confirms three reads when a slot is available. [PhaseRosterZero](source/game.asm#L15396) resembles a roster stop. Traversal of that zero and ordinary gameplay activation of the extra spawn remain unconfirmed.

[Manual Data](../analysis/manual-fallback.md) records R1-C under the user exception. The meaning remains open at physical $1E904–06 in PRG 15. [UnresolvedAfterPhase](source/game.asm#L15484) has no established entry. The [redirect review](../analysis/redirect/r2-boundary/review.md) found no supported indexed access, split reference or dispatch. A separately established caller or layout could distinguish RTS stubs from padding. No new structural leads.

The recurring audio and background tails, form identities and ordinary callers of the linked trail and alternate continue routines retain the [prior limitations](../analysis/round-1/commentary/uncertainties.md#other-limitations).
