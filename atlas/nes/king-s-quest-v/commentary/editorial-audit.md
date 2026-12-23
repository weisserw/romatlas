# Editorial audit, round 3

Baseline: pass-004 (1449 regions, 524,304 file bytes classified, 0 unknown).

## Read this round
- **Handlers, init routines and tasks of single rooms:** all 399, description against instructions. 93 now have a hand-written description; for the others the generator was rewritten and its new output read. The new output was compared with the instructions wherever it named a condition it could not explain, and in samples elsewhere.
- **Room scripts:** the command lists of all 352. Each has a name; 128 also have a comment, the others only the generated note of where they start.
- **6502 code:** comments against instructions for bank 0 (0x0000-0x135F), the sound driver (banks 28 and 29) and banks 30 and 31, small opcode stubs included. Tables in these banks were only skimmed.
- **Bytecode:** every comparison whose carry result is used, with its comment.

## Checked by script only
- Every rendered record: the decoder must emit exactly the bytes of its region, or the build stops.
- Names mentioned in comments, against the defined labels.
- Which commands and routines start each song and effect. Numbers worked out at run time are not covered.

## Not read or viewed
- The 1106 message texts as a whole (they were not proofread), most room records and response lists, longer game tables.
- Tile maps, sprite frames, CHR tiles, note streams and samples. Nothing was viewed or listened to.
- Shared bytecode routines were not all read again; the hand-written notes of round 2 stand, apart from the corrections below.

## Corrected this round
- The nine points of the round-2 redirect.
- In comparisons the bytecode carry flag means "less than". The generator had it reversed, so conditions of the form "at least" were wrong. Four hand-written notes had a similar error: NearWolf, CastleBeastTask, CmdApproach, and the task now called MordackAmbushTask.
- The labyrinth "beast" routines show Cassima leading the way.
- 6502 notes: SelectPatchFrame, the accepted cell values in the edge search, EffectVibrato, WaitForPress, TaskContextLow, ClearPaletteAndScroll, MaskSpriteBehindScenery, MoveCursor, RunTask.
- Songs and effects started by bytecode were listed as never started.
- Names: 352 scripts, 87 event flags, about 45 actors, 21 routines without a label, 12 global handlers, and shared handlers such as DesertWest, SeaEast and GrahamWades.
