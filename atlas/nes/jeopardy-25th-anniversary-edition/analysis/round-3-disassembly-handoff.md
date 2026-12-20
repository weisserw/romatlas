# Round 3 disassembly handoff

- Input `pass-002`, output `pass-003` (`maps/pass-003.json`, `generated/pass-003`). Map validates; rebuild is byte-identical.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

## What changed
Lead L8: all 30 corrections were checked against the ROM and the code that reads it. 26 are accepted as proposed, 4 amended, none rejected. 27 affect the map and are applied there. The other three concern source comments only.

- 35 regions have new comments. Region IDs, offsets, lengths, kinds, provenance, evidence and order equal `pass-002`.
- The kinds still fit: the misdescribed tiles and glyphs are all Image, the text is Text.
- Five regions are renamed:

| Region | Old name | New name |
|---|---|---|
| 796, bank 0 $865D | `TileNameCursor` | `TileDimExclamation` |
| 1222, bank 1 $93A7 | `TilesBoardFrame` | `TilesBoardFooter` |
| 1223, bank 1 $941F | `TilesBoardSpacer` | `TilesBoardValues` |
| 1226, bank 1 $9663 | `TilesBoardTrim` | `TilesBoardTitleBottom` |
| 1227, bank 1 $9744 | `FontBoardValues` | `GlyphsBoardTitleTop` |

Comments only: 774, 802, 803, 804, 806, 813, 873, 905, 906, 976, 1021, 1124, 1184, 1207, 1220, 1225, 1433-1442, 1444-1447.

## Amendments
Use these instead of the text in [corrections.json](redirect/round-2/corrections.json).

| Entry | Amendment | Reason |
|---|---|---|
| `FontBoardValues` | Name is `GlyphsBoardTitleTop`, not `GlyphsTitleTopHalf` | Pairs with `TilesBoardTitleBottom` and cannot be taken for the title screen |
| `EffectKeyPressed` | "Keyboard, entry and board sounds." Drop "for the player" | `EffectKeyCursorMove` also plays when a computer types a blank |
| `EffectBuzzRefused` | "Played when a contestant who has already missed the clue tries to buzz." | Absent contestants get no sound |
| `TextLessThanFive` | "Its middle line has extra end marks on the space after THAN and on the dollar sign" | The proposed wording could be read as marks after the dollar sign |

## For commentary
- Start from `pass-003`. Rename the five labels and every use of them.
- Apply all 30 corrections to `commentary/source/game.asm`, with the four amendments. `LoadBoardFont` keeps its proposed comment.
- Source only: rename `@copy_cursor` to `@copy_exclamation`; explain the `DelayLoop` call in `WaitSprite0Split`; explain and rename the wait in `TitleScreenFrame`.
- Remove the two answered items from `commentary/uncertainties.md`: other portraits not rendered, and board tile runs not checked.
- `commentary/` was not touched and still refers to `pass-002`.

## Limits
The raster lines quoted for `WaitSprite0Split` were measured in round 2 and not measured again. The cycle counts behind them were recalculated and agree.

## Open
No disassembly lead remains. No new toolkit issue.
