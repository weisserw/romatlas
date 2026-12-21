# Pass-003 uncertainties

The [five Manual Data exceptions](../analysis/manual-fallback.md) preserve the ambiguities from [pass-002](../analysis/round-2/commentary/uncertainties.md). Each name marks a location in this listing. None establishes a data format or an executable entry.

* In PRG 10 the [drum](source/game.asm#L3500) and [effect](source/game.asm#L3751) paths suggest attempted BIT skips. Both leave $07 behind. The ordinary drum load has an observed entry and the effect load has a static branch target. See [NES-001](../analysis/toolkit-issues.md).
* In PRG 12 the [contact probe](source/game.asm#L7762) jumps over a possible return. No listed portal subtype reads it. In PRG 14 the [passive handlers](source/game.asm#L14773) begin one byte beyond another possible return. The [item vector](source/game.asm#L14865) resumes after the third. The [prior comparison](../analysis/redirect/r2/review.md) found no matching layout that established an entry at any of these bytes.

The burst shortcut's caller, score suffix use, art identities, grid extensions, temporary portal reads and startup $4800 intent remain uncertain. No new evidence changes the [prior review](../analysis/round-2/commentary/progress.md).
