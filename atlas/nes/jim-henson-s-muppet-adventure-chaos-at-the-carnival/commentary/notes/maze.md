# Maze (banks 6/7) commentary notes, round 2

Status: bank06.asm and bank07.asm are on pass-002 with no carry markers left. check.py reports 0;
build.py --own reports OK byte-identical. Physical offsets are file offsets.

Resolved by pass-002 (round-1 "New in bank 7" questions): 58236..58384 is now the
Maze_ItemLayouts chain; 60162..64093 is the continuation of the level records and wall lists, with
the unreferenced tails labelled Maze_UnusedLevelRecords and Maze_UnusedWallLists.

## Names introduced this pass
- Code: Maze_UnusedEntryC ($8009), Maze_RestorePalette ($81FF), Maze_ShowLevelInScore ($8CDF),
  Maze_ClearRowBuffer ($8CF0), Maze_PlaceAltSprite0A/B ($8DAC/$8DBC), Maze_LinkToNextLevel ($8DE6).
  All have no caller, list word or pointer in banks 6/7/14/15.
- State lists: Maze_HiddenStates, Maze_PlayerStates, Maze_ChaserStates, Maze_ItemStates,
  Maze_StunnerStates, Maze_RoamerStates, Maze_ThrowableStates (type 6), Maze_LureStates (9),
  Maze_Type7ThrowableStates, Maze_Type4ThrowableStates, Maze_CtrlStates.
- Data: Maze_ObjectLayouts ($96C5), Maze_ChaserLayouts ($9C1E), Maze_ItemLayouts ($A36C),
  Maze_BlockMaps ($9A3D), Maze_AltSprite0EntryA/B, Maze_WallLists ($B26B), Maze_UnusedLevelRecords
  ($B092), Maze_UnusedWallLists ($B95C).
- Removed the carry labels Maze_PaletteSetsNew (now an unlabelled pad byte $8EA8),
  Maze_LevelRecordsNew and Maze_LevelWallListsNew.

## Unresolved (tentative meanings)
- Type 7's state list runs on into type 4's list, so after state 6 a type 7 throwable respawns and
  goes through the sequence again. Whether this is intended (a reusable throwable) is unknown.
- Maze_LinkToNextLevel reads Maze_HudFrameList as a 4-way level table indexed by stageVar2, so it
  is probably a leftover from an earlier level-link design. The link actually used is the level
  controller's Maze_CtrlWaitClear (spawnGroup++ when mazeLevelClear is set, then a redraw).
- Final level (r2-a, artificial start: spawnGroup=$1D, mazeLevelClear=1): the controller moves to
  level $1E; its items sit at (x,y) = (28,56), (8,24), (108,24); the third item runs
  Maze_FinishStage (keysCollected 0 -> 8, modeStep 5, then the key screen) via the final-item
  template path $914F.
- Spawn pointer words 31-33 and Maze_LevelPaletteIndex bytes beyond the last level are probably
  never indexed: spawnGroup stops at MAZE_FINAL_LEVEL ($1E).

## Structural questions for redirect (bounded checks)
- 53063..53067 ($8F37, 0B 0C 12 13), 53208..53213 ($8FC8, the opposite-direction bytes),
  53544..53554 ($9118, 5 x 01 02) and 56363..56366 ($9C1B, 01 01 D9, a 1x1 block-map shape):
  no reader was found. A bounded read-watch on these ranges over one cleared maze level would
  confirm they are unused.
- Level-record bytes other than $00-$02 and $0A-$0C (item cell row/column indexes), $14/$16/$18 (template offsets) and the
  junction grid at +$1E: check which offsets are read, to settle the record layout.
  Use a read-watch on one record, e.g. 59106..59184 (record 0).
