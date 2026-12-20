# Round 1 commentary handoff

- Scope: all 131,088 bytes of checkpoint `pass-001`: 774 regions, 306 of them code. Status: complete, no remaining ranges.
- Source: `commentary/source/game.asm`. Reading copy: `commentary/reading-after.asm`. Phase-1 maps are unchanged.
- Verification: byte-identical rebuild. `commentary.py audit` passes with 774 regions and 847 units reviewed. An in-memory archive recipe also reproduced the source exactly.

## Checker (`analysis/tools/check_commentary.py`)
| Check | Result |
|---|---:|
| Code regions without a purpose comment | 0 of 306 |
| Raw ROM / RAM or register operands | 0 / 0 |
| Address-like / generic names | 0 / 0 |
| Duplicate main memory equates | 0 |
| Deliberate scratch-byte role names | 138 for 32 bytes |
| Identical / near-duplicate comments | 0 / 8 pairs |
| Numeric immediates left | 1,449 |
| Data regions relying on a group comment | 255 |

The near-duplicates describe parallel routines and tables. Most remaining immediates are tiles, PPU addresses, counts and colours.

## Phase-1 labels or roles contradicted by the code
| Phase-1 label | What the code shows | Source name |
|---|---|---|
| `AnswerAccepted` | Returns 1, which means wrong; 0 means right | `RejectAnswer` |
| `ShowFinalAnswerScreen` | Opens the clue after a Daily Double wager | `ShowDailyDoubleClue` |
| `FinishGetReady` | Runs after all final answers | `FinishFinalAnswers` |
| `LoadFaceTiles` | Rebuilds the whole contestant display | `ShowContestants` |
| `StartPadRepeat` | Rearms the long delay after directions are released | `RearmPadRepeat` |
| `PodiumAttributes` | Used only by the legal screen | `LegalAttributes` |
| `TilesTitleLogo` / `TilesMonitor` | Clue monitor / podium tiles | `TilesClueMonitor` / `TilesPodium` |
| `TilesSetupB` / `TilesSetupC` | Title logo / globe tiles | `TilesTitleLogo` / `TilesGlobe` |
| `SoundCmd0C_SlideDown` / `0D_SlideUp` | They change the period, so pitch moves the other way | `PitchUp` / `PitchDown` |
| `SoundCmd12_Rest` | Extends the current note | `SoundCmd12_Hold` |
| `Face0_Frame10` and similar | Entry 10 is usually the next portrait's neutral layout | `Portrait1_Expression0` |

No region boundary was found to be wrong.

## Findings
- Lead L3 / Q4 is answered by static reading: portrait 6 uses expressions 0-5 and 8, so entries 9 and 10 are never selected.
- Answer checking searches for required words. Lowercase letters in a stored response accept any typed letter.
- A category-title width count compares with zero page where constants appear intended. The effect is at most one column.
- After player 3's final wager, `NextFinalWager` reads past `ContestantAbsent` and can overwrite `LeadingPlayer`; no later effect was found.

## Questions for redirect
1. Update the phase-1 labels above in the map?
2. L1: does anything read `TextLessThanFive`? No reference was found.
3. L2: confirm player 3's A or B buzz with three human players.
4. L4: compare a bank 2 and a bank 3 topic with RAM after unpacking.
5. Capture `LeadingPlayer` ($A4) after the last final wager to confirm the out-of-range write.

Open meanings are listed in `commentary/uncertainties.md`. No new runtime tests were made in this phase.
