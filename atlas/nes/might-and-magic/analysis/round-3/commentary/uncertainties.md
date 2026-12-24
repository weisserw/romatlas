# Pass-003 uncertainties

See the [prior review](../analysis/round-2/commentary/uncertainties.md) for continuing limits on event fields, variable bank targets and artificial BRK execution. The three new return slots have static structure only. Their callers, if any, remain unknown. The scan in CheckEnemySwap has a loop edge but its initial comparison uses A twice with the same count. No normal path into the swap is claimed.

[Pass-003 evidence](../analysis/r3-review.md) resolves the prior paired-return question. Physical $1E016 could be an audio NOP or spacing. At $3B121, $3CBD9, $3CC4B, $3CFD2, $3DAF0 and $3E4CD an isolated return byte could also be spacing. See the local boundary notes in source/game.asm. A separate entry or a repeated wrapper with a demonstrably corresponding slot could discriminate. The paired returns alone do not resolve single bytes. No new entry evidence emerged during commentary.
