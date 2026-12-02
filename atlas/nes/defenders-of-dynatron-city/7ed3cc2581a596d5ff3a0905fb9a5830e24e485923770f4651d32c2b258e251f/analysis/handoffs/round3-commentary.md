# Round 3 commentary handoff

## Status
COMPLETE for all currently classified source at checkpoint pass-003 (262150/262160 classified, 10 unknown
bytes in 7 runs; classification unchanged by this phase).  Editorial audit (final acceptance) left pending.

## Scope and carry-forward
- Map changed pass-002 -> pass-003: the entire round-2 commentary/ was moved (not copied) to
  analysis/round-2/commentary/ with analysis/round-2/labels-round2.json (same convention as round 1).
  commentary/ re-prepared from pass-003 (prepare byte_identical true, 1573 scaffold entries).
- Round-2 annotations (commentary/notes/*.ann) re-applied by physical/bank address; all landed on
  instruction starts.  Review credit carried for 1436 entries with unchanged (offset, length, kind) and
  unrevised text; 137 entries reviewed this round (new code/data, split regions, revised heads).
- 28 Static->Observed provenance upgrades only change the generated region headers/markers.

## New and revised commentary
- notes/24-round3.ann: all 28 new code regions (bank 1, 5, 8, 9, 10, 12, 13, 14, 15) have descriptive
  labels and block comments; caller-less L-017 routines are marked "no classified caller (reachability
  unknown)".  Examples: CheckSpecialItemMsg_Bank5Copy (exact copy of bank 15 $FE4A), SoundPauseAndPlay
  (driver entry $8009) + PlayPauseSound ($CE77, sound $62; "pause" tentative), ApplyHitWithHurtAnim,
  SetHeightFromColumnList (L-019), RestoreObjBanksKeepRegs ($C93D), ApproachPlayerX, TrySetDeferredJobA,
  ThinkHeroType9_BypassedTile (tile test skipped by a JMP; probably patched out).
- Data: HoverHeightTable/HoverXTable (bank 12 $8D2B/$8D2F, L-020), TypeByteTable (bank 14 $D1EE);
  remaining new generic data (L-023) keeps a boundary note (no consumer known).
- Fixed defects in carried text: CheckSpecialItemMsg conditions inverted; stale "no classified caller"
  heads (SetObjFrameFromTable, SetObjFrameFromBank12A/B, StepXTowardPlayer); stale MapLevelList redirect
  note; misleading "Continues" note at a bank-context split (tool fix).
- Totals: 2131 code labels (0 address-only), 412 block comments, 243 symbols, 406 routine units.

## Unknown bytes (honest notes in source)
b12 $98FC (RTS), b13 $B81E-$B81F (A9 F4), b14 $C8D1 ($18), $CA64 (RTS), $D042 (RTS), b15 $E764-$E765
(B6 15), $E7F9-$E7FA (18 60): each has a per-run note giving the competing readings; none invented.

## Verification
`commentary.py verify`: ok=true, byte_identical=true; game.asm sha256 01bbdee43c4f...d216
(commentary/verification.json).  Reading copy refreshed: commentary/reading-after.asm.

## Questions for redirect (optional; no structural change needed for commentary)
1. Are any of the caller-less routines reached through RAM vectors or computed jumps (L-017 set)?
2. Sound $62 via $8009: confirm the pause reading with a bounded run pressing Start, if pause exists.

## Remaining ranges
None for commentary of classified source.  10 unknown bytes remain (classification work).

## Toolkit
No new toolkit issues (TK-001..TK-003 unchanged).  Workspace-local helpers changed:
analysis/tools/commentate.py, analysis/tools/review_update.py.
