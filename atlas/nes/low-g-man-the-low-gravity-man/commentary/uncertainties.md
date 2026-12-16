# Commentary uncertainties

The [second structural pass](../analysis/r2/handoff.md) resolved the six [prior gaps](../analysis/round-1/commentary/uncertainties.md). The [jump](source/game.asm#L1612), [two](source/game.asm#L16885) [edge](source/game.asm#L21356) handlers, [pose](source/game.asm#L22332) and [frame](source/game.asm#L28183) routines have static returns after unconditional transfers. No incoming path to those opcodes is established. The [three empty titles](source/game.asm#L28987) point to a single data byte that the renderer skips. A separator or placeholder fits. A sentinel read would require separate evidence.

Character identities, the secondary actor reserve's precise game role, some scratch uses and the interior organization of resource streams remain open. Seven direct RAM stores reset slots without a clear individual use. Password setup also stores the final sprite palette byte at $0773 for an unclear purpose. CHR pages describe tile storage without a complete artwork index. No new structural question arose.

The [matched damage tables](editorial-audit.md) establish nine columns per row. The consumer uses HitKind directly. Player mode supplies a known four-entry mapping, while the set of object types that can reach contact remains unverified. The reserve has distinct depletion and restoration paths, but its original game term is unknown.
