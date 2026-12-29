# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

C1 redirect question for [0x1ff64,0x1ff67) in fixed PRG 15. Compare Irq, Nmi, ReturnFromInterrupt and TitleBottomSplit. Dispatch pushes A then X and the normal exit pulls twice. Is there any entry edge or separate stack contract for just the last three operations? Compare physical tails independently of handler recognition. A repeated suffix alone neither proves an entry nor excludes non-code.

- See [Irq](source/game.asm#L24163), [ReturnFromInterrupt](source/game.asm#L24654), [Nmi](source/game.asm#L24672) and [TitleBottomSplit](source/game.asm#L27578) for the stack evidence. No other physical gap is present on the D1 baseline.
- Menu setting names such as Difficulty and PossessionRule describe inferred effects on steal thresholds and restart decisions. Exact labels, some flag bits, shot animation variants, and CPU intent are tentative. Counter comparisons and assignments are the stronger evidence.
- In pair 4/5, TargetReceiver exits before LeadReceiver. The latter has its own directional table and transfer contract. This does not establish a normal gameplay route to it.
- Directives retaining grouped bytes may include several tables, adjacent tiles and residual material. Naming an operand base does not claim a complete subtable extent. Sample contents, portrait subjects, fine graphics boundaries, and sparse tail purpose remain open.
