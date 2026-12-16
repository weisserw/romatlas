# Commentary progress

Prepared verified baseline (round1-pass-003 map). All semantic review entries were pending.

## Round 1 commentary pass (2026-12-08) - complete for current source
- Method: annotation database tools/ann/*.txt applied by tools/annotate.py to the frozen before/game.asm
  (labels, symbolic operands, comments only); output source/game.asm.  tools/dense.py / tools/lst.py are
  reading aids; tools/review.py fills review.json from the source.
- Scope: all 19329 code bytes and all data/image regions (533 scaffold entries) - every routine and
  task has a header; branch targets have local labels (descriptive in key routines, mechanical
  @loop/@skip elsewhere); 200+ RAM/register symbols and constants; 0 raw ROM jump/branch targets left;
  all data blocks carry boundary/consumer notes.
- Interpretations: task system, NMI queues, metasprites, building scroll, elevator controller, player and
  enemy state machines, bullets, lamps, doors, scoring, title/attract, 2-player swap, sound driver.
- review.json: 533 entries reviewed (summaries + source lines), 739 units; editorial_audit pending.
- Verification: commentary/verification.json byte_identical=true (source sha256 da6629ba...42ba).
- Reading copy: reading-after.asm refreshed.
- Remaining / deferred: semantic confirmation by runtime of tentative meanings; table extents in generic
  data blocks; see uncertainties.md.  No source ranges left without commentary.

## Round 2 commentary pass (2026-12-08) - complete for current source
- Baseline: round-1 commentary archived intact at analysis/round-1/commentary/ (diff-verified copy);
  fresh `commentary.py prepare` from round2-pass-001 (741 regions, byte-identical); tools/, progress and
  uncertainties carried over; annotations re-applied by tools/annotate.py.
- Tool fixes: annotate.py now prefers a region-start label over "previous region + length" (the split
  regions had turned e.g. FloorScrollY into BuildingRowAddrByFloor+64).  review.py records review_round
  (1 = span unchanged from round 1, 2 = new/changed) and gives table runs their group note.
  New reading aids: tools/datanames.py, tools/lbladdr.py; tools/branchnames.py suggests branch names.
- New/changed annotation: ann/60_round2.txt (80 animation-sequence/palette labels, 232 symbolic
  pointer operands), ann/61_branches.txt (all 378 mechanical @loop/@skip labels replaced; manual
  names in EnemyDecide, jump phases, scroll helpers; phase notes in EnemyStairs/EnemyDecide).
- Rewritten notes: metasprite tables (proven counts), building map tables, $C487 block (16 tables),
  BulletAnimSeqs, lamp data, player/enemy data, end-scene sequences, sound tables/sequences/demo script,
  $A281 (R1-L4 closed), StairTowardPlayer (R2-L7/R3-L1 wording), BottomFloorSequence outcomes, PlayLife
  level-clear loop, difficulty wrap, PlayerStand door wait.  Label fix: @InsideFacingLeft -> @InsideFacingRight.
- Name conflicts resolved: $D586 BulletAnimSeqs; $D6B4 LampSwingAnim (was LampAnimData/AnimSeq_D6B4);
  $F608 EndSceneLetterAnim (was EndSceneAnimData/AnimSeq_F608); AnimSeq_XXXX -> descriptive names.
- review.json: 741 entries reviewed (509 carried round-1 spans, 232 new/changed), 924 units; editorial_audit pending.
- Verification: commentary/verification.json byte_identical=true (game.asm sha256 1c94d713...e1b4);
  checkpoint round2-commentary-001 byte-identical; reading-after.asm refreshed.
- Remaining generic/unresolved: see uncertainties.md "Round 2 update"; leads R3-L1 (runtime), R3-L2 (structure).

## Round 3 commentary pass (2026-12-08) - complete for current source
- Baseline: round-2 commentary archived intact at analysis/round-2/commentary/ (diff -r identical copy);
  fresh `commentary.py prepare` from round3-pass-001 (799 regions, byte-identical); tools/, progress and
  uncertainties carried over; annotations re-applied by tools/annotate.py (no placement warnings).
- Adapted to the new layout: LampTileRow/CarStripPtrs/LinkedCarStripPtrs/ShaftTileRows replace the
  ShaftTileData+N operands; RiderBitMasks-7 / RiderClearMasks-7 replace the mid-table aliases
  RiderBitMask/RiderClearMask; HopArc operand; per-region notes for all split tables ($9CA1, $D187,
  $E61D, $F1E3 blocks), $D270 and $F378 generic notes; group notes for sequence regions adjusted.
- R4-L3 consumed: FloorVramTable symbolised at $CB7C/$CC8E and an extra site $D113 (QueueLampTile);
  FloorScrollY 9 unread entries; hop-table first bytes unread; EnemyActionTable read window;
  CompareWithCarY @CarBelowFloor -> @CarAboveFloor with the double-low-byte slip explained; shaft-fall
  contract at $D9B9; StairTowardPlayer note with the R3-L1 replay result.
- Backlog defects fixed: 7 missed immediate pointer pairs, mostly high byte first (MenuStrings,
  BlankTiles x2, PlayerScreenStrings, PlayerScreenStrings+5, GameOverString, SoundSeq_28); 7 bare code addresses in prose replaced by
  labels; stale "LayoutTablePtr purpose unknown" comment; phase headers for JumpPhase2-4.
- review.py: carries review_round from the round-2 archive (unchanged span+summary), secondary entries
  take the nearest routine header, Data_XXXX fragment notes no longer leak as group notes.
  review.json: 799 entries reviewed (431 round 1, 156 round 2, 212 round 3), 962 units; editorial_audit pending.
- Verification: commentary/verification.json byte_identical=true (game.asm sha256 cc9d402a...d0b5);
  checkpoint round3-commentary-001 byte-identical; reading-after.asm refreshed.

## Round 4 commentary pass (2026-12-08) - complete for current source
- Baseline: round-3 commentary archived intact at analysis/round-3/commentary/ (diff -r identical copy; the moved
  original is also kept at scratch/commentary-round3-premove/).  A fresh `commentary.py prepare` was run from
  round4-pass-001 (839 regions, byte-identical).  tools/, progress and uncertainties were carried over, and the
  annotations re-applied (tools/annotate.py).  Instruction-level diff to round 3 shows only the intended symbol renames.
- Map change was provenance only (40 new region starts inside code).  Every split point was checked: no comment
  block is separated from its code.  Routines that executed only in r3-a1 RAM-patched runs now say so
  (CheckRoofCrush carry, CheckPitCrush height test, PlayerCrushed, FallStep paths, EnemyRide, EnemyStairs end,
  EnemyAtShaftEdge fall, EnemyPose prone parts, SetEnemyPoseAnim, EnemyHop, EnemyCheckShaft board branch,
  EnemyFallShaft, EnemyCrushed, jump-kick hit, EnemyDecide prone).  A file-intro note explains that "Observed"
  can mean artificial only.
- R5-L2 consumed (a)-(e).  The bit0/bit1 conflict was resolved from code and metasprite data (see uncertainties).
- Renames (code evidence in the headers): ClearDuckJumpBits->ClearPoseBits; @ActionJump->@ActionProne;
  TaskEntry_10 @TargetJumping->@TargetDucking, @HitJump->@HitDucking, @HitDuck->@HitProne;
  SpawnBulletDuck->SpawnBulletHigh, SpawnBullet->SpawnBulletMid; EnemyCrouch->EnemyAtShaftEdge;
  EnemyInCar(Start)->EnemyPose(Start); SetEnemyCarAnim->SetEnemyPoseAnim; EnemyCarAnim{Right,Left}->EnemyDuckAnim*,
  EnemyCarAnim*Alt->EnemyProneAnim*, EnemyInCarAnim*->EnemyDuckShootAnim*; EnemyWaitStart->EnemyCarChaseStart,
  EnemyWait/Move/Resume->EnemyRide/RideMove/RideResume, EnemyHopToWait->EnemyHopToCarChase;
  CheckCarArrivedBelow->CheckRoofCrush, AlignWithCar->CheckPitCrush (branch names @NotRoofCrushed,
  @NotPitCrushed, @DoCheck*Crush); EnemyAdvance @CountDone->@StepAhead, EnemyAtShaftEdge @CountDone->@EdgeTimeUp.
- Header rewrites: enemy task intro ($E79E ObjAnimFlags bits), TaskEntry_10/12 hit boxes (the second box is the
  in-door state, not jumping), bullet spawner heights, EnemyCheckShaft return codes and board thresholds,
  EnemyAdvance; file intro ObjAnimFlags line.  Long comment blocks reflowed to 80 columns.
- review.py now carries credit from the round-3 archive.  review.json: 839/839 reviewed (review_round 1: 365,
  2: 125, 3: 190, 4: 159), 997 units; editorial_audit intentionally pending.
- Verification: commentary verify byte_identical=true (game.asm sha256 73bff3f2...1540); checkpoint
  round4-commentary-001 byte-identical; reading-after.asm refreshed.

## Round 5 commentary pass (2026-12-09) - complete for current source
- Baseline: the round-4 commentary was archived intact at analysis/round-4/commentary/ (diff -r identical).  The
  original was moved to scratch/commentary-round4-premove/ for the re-preparation and then deleted after a
  second diff.  A fresh `commentary.py prepare` was run from round5-pass-001 (849 regions, byte-identical).
  tools/, progress and uncertainties were carried over and annotations re-applied (tools/annotate.py).
- Map change was provenance only (10 new split points inside formerly Static code, 20 regions now wholly
  Observed).  Before the edits, the instruction-level diff to round 4 was empty.  Every split point was checked
  and no header or label was cut from its code.
- R6-L2 consumed through analysis/round5/r5_commentary_edits.py, which rewrites H blocks, renames labels and
  writes ann/80_round5.txt:
  - CheckPitCrush: the e6 explanation was corrected and the r4-a1 P1 provenance added.
  - CheckRoofCrush: the bits 5/6 roles are now stated.
  - TaskEntry_10/12: the in-door window is explained, and "$D4EC never executed" was removed.
  - PlayerStand: the door-scan contract, the standable pit and the provenance of the exits.
  - PlayerCrushed: the pit crush and right-facing provenance were added.
  - EnemyCrushed: the pit-crush jumps are noted as unexecuted.
  - Game session: the 2P loop and its provenance.
  - PlayLife: the restart-beside-door placement was added.
  - New headers: @SentBackUp ($C07B) and the CarUpdate crush-contact block ($CADD).
  - SndCmdSetSweep was rewritten, and SoundSeq_17/27 got notes.
  - CheckWalkAhead (jump-only, codes) and CarPositionClass (exact windows) were rewritten.
  - File intro: ElevFlags bits 5/6 and the ObjFloor door floors.
- Renames: TestElevCalled -> TestElevCrushMark; CarUpdate @ClearCallBit -> @ClearCrushMark,
  @HalfSpeed -> @AlternateStep; PlayerStand @DoorRightSide -> @CheckLeftFacingDoor; ObjFloor is now 17 bytes
  (comment only).  The instruction diff to round 4 contains only these symbol renames.
- review.py: credit is carried from the round-4 archive (CURRENT_ROUND 5).  Member notes such as "SoundSeq_17 (...)"
  no longer replace the group note of the run.  review.json has 849/849 reviewed (rounds 1:356, 2:118,
  3:188, 4:127, 5:60) and 1007 units.  editorial_audit is intentionally pending.
- 0 raw absolute/branch operands; only the 8 generic Data_XXXX labels remain address-based (each has a note).

## Round 6 commentary pass (2026-12-09) - complete for current source
- Baseline: round-5 commentary archived intact at analysis/round-5/commentary/ (diff -r identical; the moved scratch copy
  was diffed again and deleted).  A fresh `commentary.py prepare` was run from round6-pass-001 (852 regions,
  byte-identical).  tools/, progress and uncertainties were carried over, and the annotations re-applied.  The
  instruction-level diff to round 5 shows only the $F394-$F4DA region split and the EnemySpawnXPtrs operand rename.
- R7-L2 consumed:
  - New notes on EnemySpawnXPtrs (renamed from EnemyDoorXTable), EnemySpawnXRecords, DoorXByFloor, DoorXLists and
    Data_F4BF.
  - FillF4BD was dropped ($F4BD is the terminator of the floors 25-30 list).
  - The EnemyActionTable note now states the 80/81-byte end ambiguity.
- Defect fixed: the SpawnEnemy header said a pending document door's X is used.  The code skips that X.  The header
  now also covers the Temp0 and WorkA1+1 staleness and the static retry at $EFF9.  The SnapToDoorX header was expanded.
- review.json: 852/852 reviewed (review_round 1: 353, 2: 117, 3: 187, 4: 127, 5: 60, 6: 8), 1009 units; editorial_audit
  pending.  0 raw absolute or branch operands.  9 generic Data_XXXX blocks, each with a note.
- Verification: commentary verify byte_identical=true (game.asm sha256 3c10c084...72ade8).  Checkpoint
  round6-commentary-001 is byte-identical.  reading-after.asm was refreshed.

## Final editorial acceptance (2026-12-09) - complete
- Map labels were reconciled through the RPC map.annotate path (81 labels; label only; $F2B6 = EnemyDuckShootAnimRight).
  Checkpoint final-001 is byte-identical.  Round-6 commentary archived at analysis/round-6/commentary/ (diff -r identical).
  Re-prepared from final-001 (852 regions).  source/tools/review/uncertainties/progress carried; annotate.py reproduces
  the carried game.asm exactly.
- R8-L1 notes added; the sweep fixed $EC62->$EC67, OverlaySelect, JoyNHeld/JoyNEdgeA and CarStripTables.  The
  instruction-level diff to round 6 is empty.
- review.json: 852/852 reviewed, 1009 units (review_round 7: 9 entries).  editorial_audit is reviewed.
  See editorial-audit.md.
