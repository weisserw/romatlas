# Commentary progress

Prepared verified baseline (commentary/before, reading-before.asm) from maps/pass-002.json
(round 2). The round-1 commentary (baseline maps/pass-001.json) is preserved unchanged
under analysis/round-1/commentary/.

## Round 2 commentary pass (2026-12-06)

Scope: ALL currently classified source of maps/pass-002.json (565 regions; review
scaffold 576 entries incl. 11 Unknown gaps = 13 bytes) plus notes on every Unknown byte.

Method (unchanged machinery): source/game.asm is generated from the frozen before/game.asm
by tools/apply.py using tools/annotations.txt. Round-1 annotations were carried by bank:CPU
address (physical ranges); apply.py reported no stale keys after the edits. Edit
annotations.txt, rerun `python3 commentary/tools/apply.py`, `python3 commentary/tools/review.py`,
then `scripts/commentary.py verify` and `read`. New directive `label B:ADDR NAME` names a
branch target without making it a routine entry. apply.py also writes tools/names.json.

Changes this pass:
- Newly classified ranges named and explained: CourtEdgeTilesLeft/Right (CHR tiles for
  pattern table $1B00, StreamCourtEdge header corrected - not nametable columns),
  ScrollEdgeTables, ZoneCellTable, DirCellOffsets (+ generic tail $8BE8), PlayerAttrTable,
  ZoneCellTable2, FoulTextTiles/MenuCursorY extents, MenuLevelCursorX, VramString21/36,
  Sprite0Template, PlayerCountTable; L-008 fall-throughs (BallBounce_StoreHeight,
  BallFloorBounce_Stop); 19 L-009 fragments with names and "reachability unknown" notes
  (e.g. Multiply16By8, SubAFromPtrZpX, QueueTwoVramStrings, ReadPlayerPadNoSteer,
  HumanTrySteal, MergePadsAll, ClearMemPage). Remaining 13 Unknown bytes (L-010, L-011)
  carry per-site notes.
- Corrected round-1 defects: TeamShortNames -> TeamHalfTimePalettes and RankTiles ->
  WinnerTeamPalettes (they are palette colours patched into VRAM palette records;
  CopyTeamPalette4, PatchWinnerPalette); Block_AE70 -> EndingPaletteRecord; Sprite0Init
  ($0200, 4 B) -> OamBuffer (256 B); $04/$05 renamed Temp4/Temp5 with PadRaw1/PadRaw2 kept
  as constants in the controller code; SndOctave limited to 3 bytes (overlapped
  SndReadPtr); TipOffSetup "metasprite bases" -> guarded opponents (ObjMarkSlot);
  MarkIfOpponentIdle -> JumpIfManShooting, ChaseBallCarrier -> ChaseMarkedPlayer;
  ApuDelay header.
- All raw RAM/ROM operands now symbolic (new RAM names ObjFaceAngle, SndReturnLo/Hi,
  SndSq1PeriodLoSaved, SndTmpPtr, write-only/read-only bytes Unused1E/Unused24/Unused37,
  PlayerSetup2D, PauseLock; StackPage; table-offset operands).
- State constants: 62 player-state (ST_*) and 13 ball-state (BALL_*) constants, applied
  automatically to 202 immediate operands stored to / compared with ObjState in banks 0/7.
  Player state handlers renamed by behaviour (e.g. PlayerState_ShotAir, State_HumanDefence);
  headers rewritten with the state number and constant.
- Branch labels: 0 mechanical `_Skip/_Join/_Continue` labels remain (was 241 in round 1):
  improved derivation in apply.py plus 104 hand-named labels after reading the code.
- 21 entry points that had no header got one; prose addresses replaced by RAM names where
  named.

Result: 428 routine entries, all descriptively named; 1232 labels; 610 review units;
review.json 576/576 entries reviewed (editorial_audit pending for final acceptance).

Verification: `scripts/commentary.py verify` -> ok, byte_identical=true
(commentary/verification.json); reading copy refreshed (reading-after.asm).

Deferred: none for readability. Tentative interpretations: see uncertainties.md.

## Final acceptance / editorial cleanup (2026-12-06)

Targeted editorial review with round-2 review credit reused (no whole-source reread). Applied the
round-2 redirect findings: GameMode 6/7 have no natural writer, ties end without overtime, and
artificial-only execution is noted for Mode6_ReturnToTitle, the SetupFreeThrowLineup body and
ShotRelease_StartDunkCutscene (renamed from ShotRelease_SetNonCourtScreen). L-010/L-011
rejection notes added. Also fixed stale names and wrong headers, and replaced about 60 raw
addresses in prose with existing symbols (details in editorial-audit.md). review.json
editorial_audit = reviewed. `commentary.py audit` -> ok, byte_identical=true, 576 regions /
610 units reviewed; reading-after.asm refreshed. Classification still incomplete (13 Unknown bytes).
