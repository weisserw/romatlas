# Round 1 commentary handoff

- Status: COMPLETE (current-source readability for all classified source). Not a
  classification change: ROM classification stays 98.57% (3,749 unknown bytes, 80 ranges).
- Input: checkpoint pass-001 (maps/current.json == maps/pass-001.json; analysis/state.json).
- Commentary workspace: commentary/ (prepared by /root/romatlas/scripts/commentary.py prepare;
  frozen before/, baseline.json, phase1-state.json untouched).

## Verification
- commentary/verification.json: ok=true, byte_identical=true (fresh run after final edits,
  `python3 /root/romatlas/scripts/commentary.py verify <workspace>`).
- Reading copy refreshed: commentary/reading-after.asm (reading-before.asm frozen).

## Covered scope / readability
- Source split into game.asm, hardware.inc, ram.inc, bank0..6.asm, fixed.asm; generated
  reproducibly from before/game.asm + knowledge base commentary/tools/kb_*.py by
  commentary/tools/build.py (edit kb, run `build.py emit`).
- 1,141 code labels named (989 hand-commented routine headers; 150 trampolines/API slots/
  stubs/dispatchers with generated descriptions); no address-only routine names remain.
- 217 RAM symbols (+scene-local aliases), MMC1/PPU/APU register names, SCENE_*/REQ_* constants;
  ~490 rarer RAM operands keep numeric form.
- Branch labels: hand-named in core paths, otherwise mechanical/condition-derived
  (565 plain @skip remain) - adequate but the thinnest part of the readability.
- Pointer immediates rendered as #<Label/#>Label; dispatch tables as .word lists.
- Every unknown range carries a note (size, neighbours, code-likeness, operand references, lead).
- review.json: 1,593/1,593 scaffold entries reviewed with source locations, 1,456 units;
  editorial_audit pending (final acceptance gate not run).
- Assessment: routine-level purpose is documented everywhere; core systems (reset/NMI/main loop,
  FarCall, scenes, PPU upload, math, ball physics, count/game-over logic, base coverage,
  fielder states, runners, password, ending/credits cheats) are explained in detail; menu UI
  helpers and AI/physics formulas are described at data-flow level with tentative wording.

## Examples
- fixed.asm: NMI (four documented paths), FarCall (MapperBusy retry), SceneFrameTable as .word,
  CheckCameraCheatInput (matches published cheat), AssignBaseCoverage (P/C/1B/2B/3B/SS numbering).
- bank1.asm: CheckGameOver (7-inning regulation, 10-run mercy, 14-inning cap, walk-off),
  ResolvePitchCount (@strikeout/@playOver/@nextPitch).
- bank4.asm: Fielder_S5_HasBall (A+direction throw targets), RunnerInput.
- bank6.asm: CheckCreditsInput (hidden credits input), EncodePassword/CheckPassword.

## Structural questions for redirect (details: commentary/uncertainties.md)
1. Fixed $D760 (file 0x1D770, 33 B generic data) is SceneFrameTable: 16 code pointers + RTS
   ($D780 = scene-0 handler). Entries point into unknown $D86A (0x1D87A+112, scene 4 between
   innings), $D91B/$D93B (0x1D92B+64, scenes 8/9 lineup-change), $DAD0 (0x1DAE0+94, scene $0F).
   Test: normal 3-out half-inning end (scene 4); A/B during an at-bat (scenes 8/9).
2. Bank 6: SetupSequence1 stores $B2CE,$B2FC,...,$B46C into $06B1-$06C4 and SeqStep0..9 jump
   through them -> nine 25-byte unknown ranges 0x1B2DE.. and 0x1B47C are code targets;
   SetupEnding stores $B879 (inside unknown 0x1B87A+78) the same way (L-001).
3. Bank 5 $B3C2 (0x173D2, 13 B unknown): data - two tune ids (lda $B3C2,x) + start of
   PlayerRecordPtrs word table (lda $B3C4,y/$B3C5,y).
4. Bank 4 $95B5 (0x115C5, 76 B unknown) read by MoveStep as a table; $BCE8 (0x13CF8, 2 B)
   read by ScriptedFielderPose.
5. Fixed $E331/$E391 (0x1E341/0x1E3A1, 32 B each): complete MMC1 control/PRG write routines
   with retry, no caller found.

## Unresolved meanings
- Scene $0F purpose; terrain property tables A-E; player record rating semantics; sound
  sequence format; CPU AI thresholds; several bank-0 menu sub-mode names (tentative);
  role of $05E5 sequence 1 (tentatively home-run trot).

## Remaining gaps
- None for current-source readability. Classification gaps unchanged (see leads L-001..L-006).

## Toolkit
- No toolkit issues found in this phase (analysis/toolkit-issues.md unchanged).
