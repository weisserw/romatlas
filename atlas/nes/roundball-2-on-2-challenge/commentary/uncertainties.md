# Commentary uncertainties

The [C1 question](../analysis/round-1/commentary/uncertainties.md) about [0x1ff64,0x1ff67) is structurally resolved. [D2 comparisons](../analysis/d2/check.txt) support [InterruptRestoreFragment](source/game.asm#L27704) in fixed PRG 15. [Irq](source/game.asm#L24245) and [Nmi](source/game.asm#L24754) save A then X. [ReturnFromInterrupt](source/game.asm#L24736) and [TitleBottomSplit](source/game.asm#L27660) illustrate the required first pull. The fragment matches the remaining three instructions. No separate transfer, execution or original layout is established.

[R2](../analysis/redirect/r2-menu/review.md) resolves two [menu rows](source/game.asm#L20888). STEALS changes the comparison in [TrySteal](source/game.asm#L12655). OUTS selects LOSERS or WINNERS for basket restarts. A general difficulty effect has no support here.

- Summary $48 reads 3 ON 3, but selector $4B is blank. [FormatMenu](source/game.asm#L17742) stops at 1. [OptionCompatibility](source/game.asm#L18098) returns $DA at $18 and $58, which would set format 2. R2 found only formats 0 and 1 in 22 combinations from the one-player exhibition default ($01), even allowing four controllers and unrestricted side and control choices. This tests repeated single-row edits. Other initial or saved states remain unproven.
- Some flag bits, shot animation variants and CPU intent remain tentative.
- In pair 4/5, TargetReceiver exits before LeadReceiver. The latter has its own directional table and transfer contract. This does not establish a normal gameplay route to it.
- Directives retaining grouped bytes may include several tables, adjacent tiles and residual material. Naming an operand base does not claim a complete subtable extent. Sample contents, portrait subjects, fine graphics boundaries, and sparse tail purpose remain open.
