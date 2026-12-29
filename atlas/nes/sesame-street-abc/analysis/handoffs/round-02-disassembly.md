# Round 2 disassembly handoff

- Start commentary from **pass-003**: maps/pass-003.json, generated/pass-003, analysis/state.json. maps/current.json is identical.
- ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown). Incomplete.
- Unknown: file 12787 ($B1E3) and file 25491 ($E383).
- Steps: pass-002 applied the 33 redirect proposals (none rejected). Pass-003 applied the ten name corrections of L-008.
- Verification: map valid, byte-identical rebuild (../pass-003-verification.json). Offsets, lengths, ids, order and provenance are the same as in pass-001.

This list is complete: 44 regions differ from pass-001. (E) means the evidence text changed.

## Source needs an edit (2)
| Region | CPU | Map change | Source now |
|---|---|---|---|
| 399 | $B1E3 | code to unknown; label UnknownByteAfterWheelFrameRotate; evidence, comment, view and confidence | UnusedReturnAfterRotate, described as an RTS |
| 693 | $E110 | label UnreferencedBytesBeforeCellEdgeOffsets; evidence: belongs to neither neighbor | PieceRecordTrailer |

commentary/uncertainties.md mentions both.

## New label, already used by the source (33)
Only the records need to be carried over.
- Sound: 36 SoundCmdAllowRestart, 50 SoundCmdPitchSlideUpPeriod, 51 SoundCmdPitchSlideDownPeriod
- Wheel: 255 ShakeSelectedLine, 256 WheelMenuLineDelays (E), 358 NmiDrawLeverPressed, 359 NmiDrawLeverUp, 373 DrawStillWheel, 378 NmiDrawStillWheel, 379 StillWheelTiles (E), 386 FireworkPalettes, 442 TallGlyphBitmap (E)
- Board: 472 SpawnDuckSprite, 475 DuckLayout, 476 DrawBathroomWall, 478 DrawWallSquare, 479 WallSquareTiles (E), 498 OpenFrameGap, 499 FrameGapOffsets (E), 500 DrawOpenFrame, 501 OpenFrameTiles (E), 502 ClosedFrameTiles (E), 503 QueuePieceShadow, 508 NmiDrawPieceShadow, 520 DrawBottomArrow, 521 DrawLeftArrow, 522 DrawRightArrow, 523 DrawTopArrow, 544 GoalRowDistanceLimit (E)
- Splash menu and editor: 570 DuckCostumes (E), 701 MoveDuckToSide
- Dance: 734 WalkDancerRight, 738 WalkDancerLeft

## New label of a follow-on part, not a label in the source (5)
375 DrawStillWheel_Part1, 377 DrawStillWheel_Part2, 474 SpawnDuckSprite_Part1, 505 QueuePieceShadow_Part1, 507 QueuePieceShadow_Part2.

## Evidence text only (4)
105 AsciiToTileTable, 385 FireworkTablePrefix, 419 SlotTablePrefix, 545 AttributeCellWalk.

## Notes
- Other map names still differ from the source in wording only, for example PieceRecordNN and MusicPatternNN. They are not wrong and were left alone.
- L-001 and L-007 have no further local test. No lead is ready.
- No game run: no scenario in ../scenarios.json is open, and play cannot decide the two bytes.
- ../tools/names.py and ../tools/annotate.py now reproduce pass-003 exactly. Use annotate.py --apply only with an empty store.
- Toolkit: nothing new (../toolkit-issues.md).
