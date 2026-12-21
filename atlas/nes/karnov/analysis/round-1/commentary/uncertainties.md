# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## C1 · pass-001

The six single-byte gaps retain their physical identities in [the source](source/game.asm). Suggested redirect checks use physical offsets in hex.

* 17974 and 17B9D in bank 11. EventReturns contains biased words at index 13 and 15 of the second 19-entry group. The stored values B964 and BB8D equal the CPU aliases of the two stray returns. The dispatch pushes each word and executes RTS, which actually enters UpdateArenaSpawn and CheckStageMovementLimit one byte later. Check the two arrays for another convention or evidence of a spare handler delimiter before assigning a role.
* 1C4F2 in bank 14. The nametable helper ends in a return before the additional return. Compare other duplicated helper tails and check whether any caller can select the second exit.
* 1A4BD in bank 13. DecodeEffect loops by absolute jump over a zero. Compare other command-loop endings and the adjacent call sequence for an alignment or residue rule. The final two SoundCommandWords land inside SoundHeaders. ReadChannelPair writes through the final instruction before that data, so activation and continuation are unresolved.
* 1FCA1 and 1FE7B in bank 15. Compare the shot and palette sequences against 1FAC7 and 1FE74. Check whether a continuous repeated run on either side of each interruption establishes an isolated remnant as generic data. A match alone does not make the byte executable.

Actor and item names follow observed operations and state use. Exact enemy identities, the intended effect of EchoRomByte, some audio mode bits, alternate entry paths and stage tail formats remain uncertain. Shared zero page and the large actor area are reused across modes. Field names indicate a primary use. Stage records and bank tails use the pass-001 reference and repetition inspection, supplemented by the map, palette, event, audio and sprite consumers named in the source.
