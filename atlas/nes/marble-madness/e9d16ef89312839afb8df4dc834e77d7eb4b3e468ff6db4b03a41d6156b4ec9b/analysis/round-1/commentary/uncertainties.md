# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The page-zero state and object vectors establish handler contracts. Null slots, the restart through the reset vector and individual branch labels do not establish gameplay reachability. The six race names follow the order recorded in [gameplay](../analysis/gameplay.md). Hunter, marker, path and hazard names describe behavior. The exact screen identities of some sprites, the meaning of every surface, music cue and mask flag, and internal boundaries of some mixed graphics payloads remain uncertain. Zero-page work bytes, object links and direction arrays change role by state.

The seven unknown intervals retain their raw emission and boundary notes. See [source](source/game.asm) at lines 2029, 4369, 6377, 7330, 11121, 13516 and 17905. The useful new dependency is the biased lookup after the last pair. See [redirect question](../analysis/investigation.md#round-1--commentary).
