# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## C1 · pass-001b

- Zero page and the tile staging area change roles between screens. The global names indicate one principal use. In particular, the combat arrays overlap menu fields and the terrain pass borrows HUD storage. Names for capacities, event classes and state flags are interpretations from arithmetic, display and service use. The units and identities of every port column, encounter and pose remain uncertain.
- [Terrain](source/game.asm#L2531) resolves samples via the row directory and eight pattern pages. The [nine trailing $FF bytes](source/game.asm#L2660) sit outside the 25 by 40 index grid. Exceptional reads, filler intent and the meaning of every tile variant remain uncertain. [R01](../analysis/redirect/r01/review.md) found no handler contract at the $FF runs targeted by the World and Text interrupt vectors. [Boundary fill](source/game.asm#L2283) has a matching reachable sequence but no established incoming edge.
- The index and consumer checks in [D1-Data](../analysis/investigation.md) and the C1 operand survey support describing mixed pools collectively. Unknowns include exact internal record boundaries for shared animation frames, music streams, dialogue and scenario tables. CHR comments describe hardware planes and page identity. Scenes may share graphics.
- Contact and the forced duel outcome have artificial evidence. The [frame dispatcher](source/game.asm#L26165) and [RAM trampoline](source/game.asm#L27666) explain the call and return behavior independently of any natural route. The only supported post-reset continuation normally comes from the last bank.
