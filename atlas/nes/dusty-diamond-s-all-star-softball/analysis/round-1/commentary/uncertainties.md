# Commentary uncertainties (round 1)

Interpretations in source comments are marked tentative where they rest on data flow
rather than observation.  This file records the main limitations and the structural
questions found while commenting; no classification was changed by commentary.

## Structural questions for redirect (evidence in source; maps unchanged)

1. SceneFrameTable, fixed $D760 (file 0x1D770, 33 bytes, phase-1 generic data).
   RunSceneFrame loads pointer $D760 with immediates and jumps through word SceneId
   (LoadVectorFromTable + jmp ($24)).  The 33 bytes are 16 code pointers plus a 1-byte
   RTS at $D780 (the scene-0 handler, also entry 0).  Entries 4, 8, 9 and 15 point into
   phase-1 unknown ranges: $D86A (0x1D87A+112, scene 4 = between-innings sign), $D91B
   and $D93B (0x1D92B+64, scenes 8/9 = in-game lineup change screens; their bank-0
   logic is reached through trampolines $EF0B/$EF12, which are only called from there)
   and $DAD0 (0x1DAE0+94, scene $0F).  Suggested check: trace a normal end of a half
   inning (three outs without the mercy patch) to observe scene 4, and press A/B
   during an at-bat (Api_CheckTimeoutButtons) for scenes 8/9.  Leads L-003.
2. Scripted-sequence handlers, bank 6.  SetupSequence1 ($BC56) stores immediates
   $B2CE, $B2FC, $B32A, $B358, $B386, $B3B4, $B3E2, $B410, $B43E, $B46C into the slots
   $06B1-$06C4, and SeqStep0..9 jump through them (jmp (Temp0)).  All ten targets are
   phase-1 unknown (nine 25-byte ranges 0x1B2DE.. and the start of 0x1B47C+178); the
   bytes decode as jsr/lda/jmp code.  SetupEnding ($BD7F) stores $B5BB..$B879 the same
   way; $B879 lies in unknown 0x1B87A+78.  Lead L-001.
3. TensionTunes / PlayerRecordPtrs, bank 5 $B3C2 (file 0x173D2, 13 bytes unknown).
   PickTensionTune reads lda $B3C2,x (x = 0/1) and every PlayerStat accessor reads
   lda $B3C4,y / $B3C5,y (y = 2*player id), so the 13 bytes are data: two tune numbers
   and the start of a word table continuing into the following data block.
4. Bank 4 $95B5 (file 0x115C5, 76 bytes unknown): MoveStep reads $95B5,x..$95B8,x, so at
   least that part is a data table (movement step parameters); $BCE8 (file 0x13CF8,
   2 bytes) is read by ScriptedFielderPose as data.
5. Fixed $E331 and $E391 (files 0x1E341/0x1E3A1, 32 bytes each): complete routines
   writing Y to the MMC1 control and PRG registers with the MapperBusy retry (same shape
   as SetChrBank0/1); no caller found.  Static code candidates.
6. Phase-1 generic data that code reads as pointer/dispatch tables which could get a
   specific region type: e.g. CpuFieldMenuTable, BatChangeMenuTable, FielderStateTable
   are already dispatch tables; others such as RunnerStateTable ($9E6F bank 4),
   FieldSequenceTable ($B295 bank 6) and ScoreboardTileHandlers ($8665 bank 3) are
   rendered as .word lists only where phase 1 marked them as dispatch tables.

## Semantic limitations (not blockers)

- Scene 4 (between innings), 8/9 (in-game change screens) and $0F are named from their
  init handlers and callers; their per-frame code is unclassified.  Scene $0F's purpose
  is unknown (it calls the bank-0 CPU menu input routine).
- Bank 0 menu sub-modes (substitute / positions / order / team) follow the lineup-menu
  text order recorded in analysis/gameplay.md; the change-screen modes reuse them.
  Pinch-hitter/pinch-runner names are tentative.
- Bank 1/4 physics and AI comments describe the data flow; formulas (rating tables,
  bounce factors, CPU decision thresholds) are not decoded value by value.
- Terrain property tables A-E (banks 2/3) are per-park map properties whose game
  meaning (surface, obstacle, wall) is not established.
- Player record layout (24 bytes): name tiles at the start and ratings at +7..+13 and
  +23 are established from the accessors; what each rating means is not.
- Sound sequence command format (bank 6 ParseSequence) is not decoded.
- RAM: about 570 operand uses of less frequent RAM addresses keep numeric form; menus
  reuse game variables ($AE, $B0, $5E-$61, $8F/$90, $0340.., $03C5/$03C6); scene-local
  aliases are declared in ram.inc where the reuse was identified.
- Branch labels not named by hand are mechanical: @return (target is RTS), @loop
  (backward), or the condition tested just before the branch (e.g. @noA, @lt03,
  @SlowPitchZero); remaining @skip labels are plain forward skips.

## Unknown ranges

All 80 phase-1 unknown ranges (3,749 bytes) carry an in-source note with their size,
neighbours, the phase-1 code-likeness estimate, any operand references into them and
the lead id (L-001 bank 6 cluster, L-002 bank 2 $BB97, L-003 fixed fragments, L-004
small gaps).  They remain raw bytes; commentary does not classify them.
