# Commentary uncertainties

## Pass-002

The [byte after EffectServices](source/game.asm#L1680) at file $1806C is Manual Data by user request. Its role remains unknown. In PRG 12, CPU $805C with [12,13,14,15], it separates the fourteenth word from [EnableSceneOverlay](source/game.asm#L1689). A standalone RTS fits the calling convention. A fifteenth word would reuse the first opcode of that routine as its high byte. No known caller of [DispatchEffect](source/game.asm#L11657) selects it. The [prior review](../analysis/redirect/r1-service/handoff.md) found no decisive consumer or transfer.

- [RestoreFinaleRegisters](source/game.asm#L5121), [ResumeSymbolRead](source/game.asm#L6293) and [ResumeRecoveryExit](source/game.asm#L7738) have local stack or loop contracts. Their ordinary callers remain unidentified. The terminal self-jump never falls through to the register restore. The [message tester](source/game.asm#L2629) and several other side entries likewise have no ordinary input route established here.
- The third picture selection range is coded but the tile directories confirm only two picture sets. The end of the map initializer list, subdivisions after the inverted bit masks and late sound parameters have uncertain uses. Actor, command and cue names describe mechanisms or visible effects. Specific narrative identities and natural selection of every script remain open.
