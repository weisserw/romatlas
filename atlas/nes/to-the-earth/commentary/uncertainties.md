# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- Mixed PRG assets retain broad boundaries. I checked dispatch operands, repeated records, shape and tile decoders, position and pointer arrays, palette triples and neighboring controls against pass-001. Individual phrase, glyph and motion-program boundaries remain partial. The [scene walk](../analysis/redirect/r1-static/review.md) resolved the two fade programs at physical [20510,20522). No additional code claim follows from their values.
- The second wave setup at [ResumeWaveBase](source/game.asm#L5252) reads operands but stores consecutive values of Y. The scene walk found both $66 bytes at operand positions after $32. No aligned use was found, and the intent of those stores remains uncertain.
- The gun paths reflect code-level sensor and sprite tests. Natural aiming and successful shots remain unverified because NES-001 lacks light-gun input. See [toolkit report](../analysis/toolkit-issues.md). Counter labels describe their update and display behavior. The meaning of some special modes, bonus conditions, sound effects and per-tile assignments remains tentative.
- No unresolved code/data conflict identified. The fixed CPU view assumes MMC3 mode zero and physical slots [0,1,2,3] as established in [pass-001](../analysis/round1-note.md). ROM labels at mapper write addresses and CHR storage names do not imply CPU RAM identities.
