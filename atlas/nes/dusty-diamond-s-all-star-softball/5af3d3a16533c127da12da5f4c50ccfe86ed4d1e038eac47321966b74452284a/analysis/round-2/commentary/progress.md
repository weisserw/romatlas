# Commentary progress

## Round 2 (2026-12-08) - COMPLETE (current-source readability + editorial audit passed)

Maps changed (pass-001 -> pass-002, 100% classified).  The entire round-1 commentary is
preserved unchanged in analysis/round-1/commentary/ (diff -r identical at copy time).
Fresh baseline prepared with `commentary.py prepare` (before/, baseline.json = maps/pass-002.json,
phase1-state.json, new review.json scaffold with 1,700 entries).

### Method (resumable)
- tools/ copied from round 1; source/ is emitted by `python3 tools/build.py emit` from the new
  before/game.asm + tools/kb_*.py (do not hand-edit source/).  Names/comments are keyed by
  (bank, CPU address) = physical identity, so round-1 work carried forward; the kb entries for
  former unknown ranges were replaced (round-2 sections at the end of each kb file).
- `python3 tools/review.py` rebuilds review.json from the emitted source: 1,484 scaffold entries
  with unchanged range/kind carry round-1 credit ("round" field), 216 new/split entries were
  reviewed in round 2; provenance-split code regions get "(part)" units of their routine.
- build.py changes this round: comment re-flow with list items; far-call stubs named even when
  unreferenced; pointer-pair detection limited to indirectly used zero page (no more false
  pointers from DrawMetasprite coordinates or BallDragZ/Gravity); immediates into
  SeqHandlerSlots rendered #<Label; sized scene-local RAM aliases; NOTES (note without label);
  condition-derived branch names for sbc/cmp-memory/jsr-flag/inc/dec/bit/shift tests and
  join-point names (@callX/@storeX/@readX/@returnCarrySet); bare $0100-$07FF in prose replaced
  by the RAM symbol.

### Scope and results
- New pass-002 code (2,588 B in 60 runs) fully named/commented: scene frames 4/8/9/$0F, unused
  NMI split variant, MMC1 writers, math helpers (fixed); Seq1Handler0-9 + Seq1* helpers,
  FormationHandler0-9/FormationStep9, NextPathPoint coroutine contract (bank 6); bank-2
  DrawSignSpritesB2_Unref; bank-0/1/4/5 unreferenced helpers; 9 lone RTS bytes; far-call stubs.
- New data named: CpuPitchPlans, VisitorNameRowAddrs, SwapRowAddrs, DraftSetBitMasks,
  PlayerStatStubTable (.word), Seq1StartPoints/TargetPoints/WalkPoses, PasswordError records,
  PitchMenuCursorSprite, SignMetaspritesB2, FielderTargetTable, BatterSpriteDataA-C, etc.
- RAM: all formerly numeric operands named (~85 new symbols, 355 symbol lines in ram.inc);
  0 numeric RAM operands remain (reset-stub copies in each bank keep raw operands by design).
- Branch labels: plain @skip 591 -> 13 (@skip/@join); 86 @borrow/@noBorrow after multi-byte
  subtracts; metasprite writers hand-labelled.
- Corrected round-1 readings: SelectControlledFielder -> UpdateJumpHeight, Fielder_S2_Ready ->
  Fielder_S2_Jump, FielderControlTable -> JumpBobDeltas ($05BA/$05BB jump height/phase);
  Temp2/Temp3 are the metasprite screen y/x anchor; $B0 = PasswordError in the password scene;
  "fill" bytes at bank-6 $AF4F are the blank half of the error record.

### Verification (actual results)
- `commentary.py verify` -> commentary/verification.json ok=true, byte_identical=true.
- `commentary.py read` -> commentary/reading-after.asm refreshed.
- `commentary.py audit` -> commentary/audit.json ok=true, byte_identical=true,
  reviewed_regions=1700, reviewed_units=2358, editorial_audit=true (first run flagged
  "code region lacks reviewed units: region-4" - 803 provenance-split code regions; fixed by
  per-region "(part)" units in review.py, rerun passed).

### Remaining / deferred
- None for current-source readability.  Structural questions and semantic limits:
  commentary/uncertainties.md.
