# Round 2 commentary handoff

- Status: COMPLETE. Current-source readability done for all classified source; fresh
  byte-identical verification; reading copy refreshed; final editorial audit passed.
- Classification (separate, unchanged by commentary): 100.00% (262160 / 262160; 0 unknown),
  checkpoint pass-002 (maps/current.json == maps/pass-002.json).
- Round-1 commentary preserved in full: analysis/round-1/commentary/ (identical copy).
  Fresh baseline prepared with `commentary.py prepare`; names/comments/review carried by
  physical identity (bank + CPU address) through the knowledge base commentary/tools/kb_*.py.

## Verification / audit
- commentary/verification.json: ok=true, byte_identical=true.
- commentary/audit.json (`python3 /root/romatlas/scripts/commentary.py audit <ws>`): ok=true,
  byte_identical=true, reviewed_regions=1700, reviewed_units=2358, editorial_audit=true.
  First run flagged 803 provenance-split code regions without units; fixed (per-region
  "(part)" units of the containing routine) and rerun passed.
- Reading copy: commentary/reading-after.asm.

## Scope and readability
- review.json: 1,700/1,700 entries reviewed; 1,484 carried from round 1 (range/kind unchanged),
  216 new/split/reclassified reviewed in round 2.
- New pass-002 code (2,588 B, 60 runs) and data named and explained: scene frames 4/8/9/$0F
  (SceneFrame_InningSign, _ChangeBat, _ChangeField, _0F), Seq1Handler0-9 home-run coroutines
  with NextPathPoint yield contract and Seq1* helpers/tables, FormationHandler0-9, unreferenced
  helpers marked *_Unref with mechanical descriptions, 9 lone RTS bytes, far-call stubs.
  No "unknown range" notes remain.
- Labels: 1,559 global, 2,082 local. Plain @skip/@join: 13 (was 565 @skip); 86 @borrow/
  @noBorrow (multi-byte compare results); others condition- or action-derived.
- RAM: numeric RAM operands 0 (was ~490 uses / 111 addresses); ~85 new mechanical names with
  uncertainty in ram.inc comments. Only the per-bank reset-stub copies keep raw operands.
- Fixes of reviewed material: $05BA/$05BB are jump height/phase (UpdateJumpHeight,
  Fielder_S2_Jump, JumpBobDeltas; round 1 said "controlled fielder"); metasprite anchor is
  Temp2 = screen y, Temp3 = screen x; false pointer labels removed; $B0 = PasswordError in the
  password scene; bank-6 $AF4F "fill" is the blank error record; stale $05xx prose replaced.

## Unresolved meanings (details commentary/uncertainties.md)
- Seq1 start/target coordinates vs field spots; grand-slam pose reading tentative.
- Scene $0F purpose (RTS slot; PitchTypeMenu_Unref next to it may be its old body).
- Many *_Unref routines: role inferred from code only, reachability unknown.
- Rating semantics, terrain tables A-E, sound command format, AI/physics formulas.

## Structural questions for redirect
1. $D780 (file 0x1D790), last byte of SceneFrameTable Data: executed as the scene-0 RTS
   (SceneFrameTable entry 0). Suggest splitting it as Code; check: any SceneId-0 frame.
2. bank-4 $9B99 beq -> $9B2E (operand byte of jmp $9B2C): likely original off-by-one; check a
   play with DeferredRequest=3 while slot 4 is processed.
3. Word/pointer tables inside generic data (HitPowerTable tail $8C32 bank 1, BatterSpriteDataA-C
   bank 5, MoveSpeedTable) could get specific types if extents are established.

## Remaining gaps
- None for readability. Mechanical labels (13 @skip/@join) and generic-data notes remain where
  meaning is not established. No new toolkit issues.
