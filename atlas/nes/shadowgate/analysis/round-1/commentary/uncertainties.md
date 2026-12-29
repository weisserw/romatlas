# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

- [EffectServices](source/game.asm#L1673) has fourteen established words in PRG 12/13. File $1806C, CPU $805C with [12,13,14,15], contains $60 after the TripleFlash word and before [EnableSceneOverlay](source/game.asm#L1689). The service table starts at $8040. Index 14 would yield $A960 by borrowing the next opcode. No ordinary word in that table names $805C. An RTS stub fits the calling convention, but the isolated byte also permits a data interpretation. Keep unknown. Redirect can compare split operands, adjustments to stacked return addresses or indirect aliases with the [dispatcher](source/game.asm#L11657) and the surrounding two established boundaries. Check for a distinct read or entry contract before inferring use. Forcing the PC would test only the opcode.
- [RestoreFinaleRegisters](source/game.asm#L5121), [ResumeSymbolRead](source/game.asm#L6293) and [ResumeRecoveryExit](source/game.asm#L7738) have local stack or loop contracts. Their ordinary callers remain unidentified. The terminal self-jump never falls through to the register restore. The [message tester](source/game.asm#L2629) and several other side entries likewise have no ordinary input route established here.
- The third picture selection range is coded but the tile directories confirm only two picture sets. The end of the map initializer list, subdivisions after the inverted bit masks and late sound parameters have uncertain uses. Actor, command and cue names describe mechanisms or visible effects. Specific narrative identities and natural selection of every script remain open.

## After redirect r1-service

The [rejection review](../analysis/redirect/r1-service/handoff.md) resolves the proposed checks above. No supported transfer to $805C emerged. The possible $A960 destination restores X in its actual local context, and the effect wrapper would replace X again. The erase path can fetch through the old directory but discards the tile. Neither observation establishes deliberate storage at $1806C.
