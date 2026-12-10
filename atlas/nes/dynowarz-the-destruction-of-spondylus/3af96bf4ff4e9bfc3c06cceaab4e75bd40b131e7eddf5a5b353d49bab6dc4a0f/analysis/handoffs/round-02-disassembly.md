# Round 2 disassembly handoff

- Input: pass-001 (state restored via map.load; no prior classification changed).
- Output checkpoint: **pass-003** (maps/pass-003.json, generated/pass-003,
  analysis/pass-003-verification.json: validate ok, verify ok=true, byte_identical=true,
  map sha256 f5249e70...). pass-002 = same regions before one provenance upgrade.
  analysis/state.json saved; maps/current.json == maps/pass-003.json.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  Code 29764, Data 90203, Padding 11121, Image 131072. Per-bank table in analysis/progress.md.

## Leads
Consumed and **verified**: L-008 (120 B), L-009 (1335), L-010 (1936), L-011 (28162, generic Data),
L-012 (116), L-013 (463), L-014 (265, static code), L-015 (23, static code). None rejected/narrowed.
Produced: none. Annotation script: tools/r02_annotate.py (37 regions, evidence text per region).

## Gameplay / runtime
- S-012: tools/r02_sndtest.py (password 1965 sound test, natural inputs) observed SndCmd_SetPeriod
  $856C-$859D for sfx 17/24 (traces/round02-sndtest.json) -> Observed provenance. F6 handler $85B0
  not observed in 900 frames of track 1.
- S-007 natural boss defeat still deferred (no classification gain left; reachability only).

## For commentary (round 2)
- Write notes for the 37 new regions (labels SndCmd_SetPeriod, SndNoteEntryPtrs, SndCmd_SetTimer,
  SndCmd_PitchSlide, ShiftLeft6, EndingScreen1NametableTail, EndingScreen1Bg/SprPal,
  EndingScreen2Nametable, EndingScreen2Bg/SprPal, SoundDataHi, StaleCopy_Bank1/3/5/7/11,
  HiddenItemCountPtrs/ListPtrs, WeaponIconRecordsHi, HitboxLists, ObjHoldVertA/B,
  ObjKind13_StateAlt, ObjMoveDown1, SaveObjTemps, RestoreObjTemps, DivideBy10 + unlabelled pieces).
  Replace the stale round-1 "Unknown (lead L-00x)" comments in commentary notes.
- Apply redirect extent corrections at commentary level: SfxHeaderPtrs 26 words + $8BBE silence
  header + $8BD7 stream; VolumeEnvelopePtrs contains music streams; HitboxListPtrs 34 words (to $80A9).
  Map keeps single generic Data regions there (correct; optional future split).
- Lowest-confidence claims for audit: lone RTS bytes ($85D9,$8BA4,$95A1,$9912,$9BE8,$8F13) and
  $C75C/$DF7F (0.7), SaveObjTemps/RestoreObjTemps (0.75).

## Blockers / toolkit
None. No new toolkit issues found (analysis/toolkit-issues.md TK-001..TK-004 unchanged).
Local tools/rpcd.py bridge is single-client: run emulator scripts and map edits sequentially.
