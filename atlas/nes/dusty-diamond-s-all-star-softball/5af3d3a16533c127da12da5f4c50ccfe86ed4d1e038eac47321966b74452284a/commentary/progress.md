# Commentary progress

## Round 4 (2026-12-08) - COMPLETE (final acceptance: readability + editorial audit passed)

Maps changed (pass-003 -> pass-004, 100% classified; L-019/L-020/L-021).  The entire round-3
commentary is preserved unchanged in analysis/round-3/commentary/ (diff -r identical before
removal); analysis/round-1/ and round-2/ untouched.  Fresh baseline with `commentary.py prepare`
(1,710 scaffold entries); tools/, progress.md, uncertainties.md restored from round 3; source/
re-emitted with `python3 tools/build.py emit`.

### Method (unchanged, resumable)
- Edit tools/kb_*.py (round-4 sections appended), `python3 tools/build.py emit`,
  `python3 tools/review.py --final` (carries round-3 credit by range+kind from
  analysis/round-3/commentary/review.json; REVISED = regions whose emitted text differs),
  then `commentary.py verify|read|audit`.  Never hand-edit source/.

### Scope and changes
- pass-004 ranges: bank-5 $AE62 fragment (Code) commented in place in LoadBatterLook with
  local labels @haveCandidate/@tryCandidate/@compareSlot/@nextCandidate (all exits $AE9E;
  round-3 "$AEA2" claim corrected); bank 1 PitcherSpriteTable (.word x70) / PitcherSpriteData,
  BatteryPoseTable split into BatteryPoseTable/BatteryPoseLists/BatteryPoseRecords (symbolic
  .word), the 622-byte remainder explained as the records' tail; bank 0 FieldSelectNametable,
  DraftNametable, batting-view screen data (BattingViewMetatiles, 3 attribute tables, 4 maps)
  via ParkScreenTable (.word, split from TeamInitialTiles), DraftPlayerData fully laid out.
- Renames/corrections in carried material: QueueBlankFace -> RestoreGridFace,
  GridCellAddress -> ReadGridCellAttr, GridRowAddr -> GridAttrRowOffsets, TeamInitialTiles ->
  InningTiles (tentative), StatusPieceAddrsTop/Bottom; $B0 = Outs in BuildBattingViewScreen
  (menu alias range split); #<DraftNametable immediates in 4 routines; DrawBigSprite /
  DrawBatterPieces format rewritten (position list + parallel tile/attribute list);
  PlayerRecordPtrs/PlayerRecords/TeamNameTiles replace QueueTeamNameBatData; 22 small
  consumer tables renamed (e.g. PitchDeliveryPoses, DuelRatingDrops, BallHeightSprites,
  CpuReactDelays, FielderTerrainHandlersA-C, PasswordPromptTiles, ParkBeatenBits).
- review.json: 1,702 entries carried (74 re-read because their emitted text changed),
  8 reviewed anew.  uncertainties.md updated for the round-3 redirect resolutions.

### Verification (actual results)
- `commentary.py verify` -> ok=true, byte_identical=true.
- `commentary.py read` -> commentary/reading-after.asm refreshed.
- `commentary.py audit` -> ok=true, byte_identical=true, reviewed_regions=1710,
  reviewed_units=2370, editorial_audit=true (first run).

### Remaining / deferred
- None for current-source readability.  139 mechanical *_PtrN labels remain (loader and
  consumer stated); record-level labels inside pose/sprite data not added.

## Round 3 (2026-12-08) - COMPLETE (final acceptance: readability + editorial audit passed)

Maps changed (pass-002 -> pass-003, 100% classified; L-015/L-016/L-017).  The entire round-2
commentary is preserved unchanged in analysis/round-2/commentary/ (diff -r identical before
removal); analysis/round-1/ untouched.  Fresh baseline with `commentary.py prepare` (1,709
scaffold entries); tools/, progress.md, uncertainties.md restored from round 2; source/
re-emitted with `python3 tools/build.py emit` (names keyed by bank + CPU address).

### Method (resumable)
- Edit tools/kb_*.py / build.py, then `python3 tools/build.py emit`, `python3 tools/review.py
  --final` (carries round-2 credit by range+kind; REVISED = regions whose emitted text differs
  from round 2), `commentary.py verify|read|audit`.  Never hand-edit source/.
- build.py round-3 changes: symbolic .word targets inside named data (inner_data_ref);
  PTR_USE/pointer_note for labels created from #<lo/#>hi loads; bank-header rules kept on
  their own lines (round-2 reflow had merged them into the prose).

### Scope and changes
- pass-003 ranges: SceneFrameTable 32 B + SceneFrame_None (code RTS); HitPowerTable /
  HitPowerRowPtrs / HitPowerRows (bank 1); BatterSpriteDataA, BatterPoseTables,
  BatterPoseSwingPtrs, BatterPoseMetasprites, BatterLookTable, BatterLookSwingPtrs (2 parts),
  BatterLookEmptyRecords, SpecialBatterTable, SpecialBatterPieces (bank 5).  Removed stale
  BatterSpriteDataB/C labels; DrawBatterCloseup / ComputeHitLaunch / LaunchSpeedFrom* and the
  HitPowerRow RAM comment rewritten.
- $9B95 MoveAlongVector4: off-by-one documented as unreachable (redirect round 2).
- 13 plain labels renamed: b0 @nextPanel/@shiftToNibble, b1 @haveBatterByte x2,
  b4 @afterVectorMove/@testCoverFielder/@oddFrame, b5 @haveBallGap/@haveBallGap2,
  b6 @cmdA0toAF/@cmdA1toAF/@nextByte/@testDpad.
- Gaps fixed in carried material: 36+ *_PtrN data blocks said "Consumer not identified"
  although a routine loads their address - now name loader and callee; park map sets A-F in
  banks 2/3 (ParkMapTable lists -> MapSetX_ScreenList/AttrList/Metatiles/Screens,
  TerrainPropsA-E at the exact read addresses; former TerrainTableA-E labels sat at region
  starts); bank-6 EnvelopeCurves / VolumeScaleTable / SoundRecords (StartSoundChannel
  immediates now #<SoundRecords) / SoundSequences; notes for bank 0 $B24A, bank 1 $BAD4,
  bank 2 $BFEF padding, bank 5 $AE62 code-like fragment (redirect question).
- Remaining generic "role not established" notes: none with that wording except bank 0
  $B24A and bank 1 $BAD4 (explained, reader unknown).

### Verification (actual results)
- `commentary.py verify` -> ok=true, byte_identical=true (commentary/verification.json).
- `commentary.py read` -> commentary/reading-after.asm refreshed.
- `commentary.py audit` -> ok=true, byte_identical=true, reviewed_regions=1709,
  reviewed_units=2366, editorial_audit=true (commentary/audit.json), first run.

### Remaining / deferred
- None for current-source readability.  Redirect question: bank-5 $AE62 fragment
  (uncertainties.md, structural question 1).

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
