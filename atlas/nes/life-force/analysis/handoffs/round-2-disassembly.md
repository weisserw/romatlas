# Round 2 disassembly handoff

**Input:** pass-001 and the round 1 redirect handoff. **Output:** pass-002, validated, rebuild byte-identical.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
Rounded: two bytes are still unknown, so the ROM is incomplete.

## Lead decisions
| Lead | Decision | Deciding reason |
|---|---|---|
| R1-L1, 5:8220 | rejected, stays unknown | Only its value, its position and the missing references support RTS. The live examples counted in R1-A1 are branch targets; this byte is not |
| R1-L2, 7:EF6D | rejected, stays unknown | Same. Uncalled code nearby makes RTS more likely, but nothing ties this byte to a routine |
| R1-L3, table splits | verified, all 217 parts applied | Starts confirmed by operands, pointer tables, record size or wave format |

RTS is still the likeliest reading of both bytes. The full review is in analysis/investigation.md, "Round 2 / disassembly".

## For commentary
- commentary/source/mapping.json is still the pass-001 map. Replace it with maps/pass-002.json. No byte changed kind and no code region changed.
- 216 of the 217 parts have the name and bounds commentary already uses. The exception is `FlameTiles` (4:B62C), now 2503 bytes: the last 13 bytes of bank 4 (4:BFF3, file 81923) are a separate $FF fill region.
- Six map labels gave way to the names of their parts: PatternStreamDirectory, DestructibleTileTables, SineTables, MessagesAndStagePalettes, AttractDemoInputs, StageAssetPointers.
- Keep `LoneRts5` and `LoneRts7` as `.byte $60` with their present comments. The first row of the redirect correction table does not apply; the other rows still do.

## Open questions
- What the two bytes are. The ROM alone gives no further constraint; another revision of the game might.
- Whether the uncalled entries and the three unread sine tables are leftovers.

No new toolkit issues.
