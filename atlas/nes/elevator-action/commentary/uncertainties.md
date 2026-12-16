# Commentary uncertainties

Round 1 commentary (2026-12-08).  Phase-1 classification unchanged (100% classified).

## Interpretations that are tentative (game meaning not runtime-verified)
- Gameplay names follow the arcade Elevator Action design: red document doors (objects 13-16, task $14,
  DoorFlags), shot-out lamps darkening a floor (task $18, FloorEventTable bits 0/1, PaletteFlash*),
  stairs/escalators at the building ends (CheckStairEntry $9B24, PlayerStairs $DC05, EnemyStairs $EAA0),
  getaway car and "sent back up" (BottomFloorSequence $E2DC, SentBackFlag/SendBackFloor).  Mechanics in
  the comments are from code reading; the semantic labels are tentative.
- NmiCounter ($F6/$F7) high byte seeded with BuildingNum*16 is read as a difficulty level by enemy
  timers/bullet speed/spawning (inference from consumers).
- ObjAnimFlags bit5 (player alternate animation set after a door) meaning unknown.
- ElevFlags bit meanings: bit7 visible/initialised, bit5 called (cleared each frame), bit4 moving,
  bit3 special car reaching floor $1F, bit2/bit1 linked segment, bit0 set at the bottom sequence; partly
  mechanical only.  ElevRiders bit7 = enemy request.
- Class codes returned by CompareWithCarY/CarPositionClass/FloorPositionClass/CheckWalkAhead are
  described mechanically; their exact game meaning is not settled.
- $0582 (written at cold boot) lies inside HiScoreValue ($0581-$0586); "seeds high score" is tentative.
- LayoutTablePtr ($A5) = $C51B: consumed by SpawnEnemy as a 16-entry floor-offset table (EnemySpawnFloorOffsets).
- StairTowardPlayer ($F0C0) compares ObjFlags+7 with the enemy floor (not ObjFloor+7) - probably an original
  slip.  Round 1: never equal while the player is active (flags >= $80, floors <= $1F; 59 samples, 0 hits).
  Round 2 natural play executed the equal exit $F0CC once during a life loss; the matching state is not
  identified (R3-L1, runtime replay suggested).

## Data tables: starts known from consumers, extents inferred (round-1 text; see round-2 update below)
- Metasprite block $87C2-$973D (MetaspriteData/OffsetPtrs/AttrPtrs), building map block $AA9B-$BB2A,
  building block $C487-$C837, shaft block $D187-$D2B5, player data $E61D-$E79D (JumpArc tables overlap
  CarBobTable/RiderBitMask/RiderClearMask), enemy data $F1E3-$F4BC, sound data $FA73-$FFD9.  Sub-labels
  mark consumer start addresses only; individual table lengths are not proven.
- Generic data with no consumer found: $A281-$A284 (R1-L4), $D586-$D599 (animation-format records).
- Random source at $C91A: the elevator task reads its own code bytes as data (not a classification issue).

## Unreferenced code fragments (phase-1 R1-L2, still no caller)
$85FB, $8618, $8620, $D099, $E2D0, $EBF3, $EF4A, $F029 - each commented in source as "no known caller".

## Round 2 update (commentary on checkpoint round2-pass-001)
- Superseded: the metasprite, sound, $C487 building and building-map blocks are now exact regions
  (round-1 redirect extent proofs, round-2 disassembly); source notes state proven counts.  Still
  adjacency-only: ends of BuildingRowIndex/BuildingAttrRows; JumpArc/CarBobTable/Rider masks ($E61D-$E643);
  enemy data tables $F1E3-$F27D; FloorShaftTable/ShaftXRange/ShaftCenterX ($9CA1); ShaftTileData ($D187).
- FloorScrollY/FloorNametableBit: 8 entries beyond FloorProgress $1F with no index source found.
- Animation sequences: besides the 66 immediate references used by the disassembly, 16 more starts are
  proven by immediate pointer loads that jump/branch to a shared StartAnimSequence call ($E6A2, $E6E0,
  $E6E6, $E6EC, $E70A, $E73E, $E75C, $E76A, $E77C, $F27E, $F2B6, $F2C2, $F2C8, $F2CE, $F31A, $F366).
  They are labelled in source; the phase-1 map still lists their regions as generic data (lead R3-L2).
  Unreferenced sequence-shaped fragments remain generic: $E676 (4), $F2EC/$F2F4 (8+8), $F34A (14), $F378 (14).
- $D6BE-$D73D is labelled LampDarkPalettes (consumer: task $18 via BuildingPaletteOffset); region
  stays generic data in the map.
- BulletAnimSeqs $D586: five bullet-sprite sequences with no pointer found (probably unused).
- Unreferenced tails: $973A-$973D (after the last attribute list), $C55B-$C568 (7 extra linked-car pairs
  beyond LayoutVariant 0-7), $C836-$C837 (two $FF bytes after the door lists).
- Animation names use Right/Left from the ObjFlags bit3 facing test at the start site and Alt for the
  ObjAnimFlags bit5 variant; the visual content of each sequence was not inspected (CHR not decoded).
- Branch labels: round 2 replaced all 378 mechanical @loop/@skip labels with names derived from the
  branch test (facing, hit, input, predicate outcome) or from the action at the target (tools/branchnames.py,
  then hand corrections).  Action-derived names (e.g. @ReadObjCounter, @DoObjMove) are mechanical, not
  claims about game meaning.

## Round 3 update (commentary on checkpoint round3-pass-001)
- Superseded by exact regions (R4-L1, round-3 disassembly): $E61D-$E643 (JumpArc, HopArc, CarBobTable,
  RiderBitMasks, RiderClearMasks), $9CA1-$9D61 (FloorShaftTable, ShaftXRange, ShaftCenterX), $D187-$D2B5
  (LampTileRow, CarStripPtrs, LinkedCarStripPtrs, ShaftTileRows, generic $D270-$D275, FloorVramTable),
  $F1E3-$F27D (DecisionTimeTable, FloorStairLeft/Right, EnemyActionTable, EnemyHopArc), and the 16
  shared-tail sequences + LampDarkPalettes (R3-L2).  The old operand aliases ShaftTileData,
  RiderBitMask and RiderClearMask are gone; operands use the new tables (RiderBitMasks-7 etc.).
- Still adjacency-only: EnemyActionTable's 80-byte end (its read window reaches $F2AC; values > 3 act
  as "turn"); ends of BuildingRowIndex/BuildingAttrRows.
- Never-read bytes inside proven tables: HopArc+0 ($E62F) and EnemyHopArc+0 ($F27A) (hops index n..1),
  FloorScrollY/FloorNametableBit entries 31-39 (9 entries; consumer domain 0..30).  Corrected from
  "8 entries" in round 2.
- $D270-$D275: six bytes in the FloorVramTable word pattern; no reference found, role not established.
- CompareWithCarY ($9891): the car-above branch (renamed @CarAboveFloor; was @CarBelowFloor) subtracts the
  low bytes twice instead of computing the high-byte difference.  Effect: a car above the object is nearly
  always "far".  Whether this matters in normal play is not measured.
- StairTowardPlayer: R3-L1 answered (replay frame 964: dying player's flags $01 = enemy 8 floor 1).
- PlayerFallShaft and the 2P out-of-lives/stairs-exit code are now Observed only through RAM-patched runs
  (r2-a1); the demo abort $9E5A is the only naturally observed part of the round-3 provenance gains.

## Round 4 update (commentary on checkpoint round4-pass-001)
- ObjAnimFlags bit0/bit1 conflict (R5-L2 d) resolved from code and data, with a tentative game meaning.
  Bit0 = duck pose: its hit box (14 px, |dx|<8) is the same as the ducking player's, and it shows sprite
  $36/$37 (16 px tall).  Bit1 = "prone" pose: the hit box is 8 px tall and |dx|<16, the shot is the lowest
  bullet (offset 4), and sprite $3E/$3F is 8 px tall and 24 px wide, drawn on the base line.  "Jump" (the
  name used in rounds 1-3) is contradicted.  "Lying flat" is an inference from metasprite geometry; the
  sprites were not rendered.  Why the prone loop alternates $3E with the duck sprite $36 is not known.
- Bullet heights: SpawnBulletHigh ($0E) / SpawnBulletMid (6) / SpawnBulletLow (4) px above the shooter's base
  line (was SpawnBulletDuck / SpawnBullet / SpawnBulletLow; the old "Duck" entry is the highest shot).
  Standing shots miss duck/prone targets by one pixel, which matches r3-a1 e7.
- Enemy shaft fall: ObjCountdown has no enemy initialiser (only the unreferenced $EBF3 sets $1E).  A
  natural fall after about 256 cumulative shaft-edge logic frames is plausible but not observed.
- Natural reachability is still not established for the prone action ($F7 >= 94 statically), enemy car
  boarding/hops, EnemyRide, the enemy and player crushes, the enemy shaft fall and the jump-kick hit.
  All of these ran only in RAM-patched r3-a1 scenarios.
- CheckPitCrush interior/MarkCar ($9BFD-$9C51) is still static; the e6 setup failed for an undetermined
  reason.
- Generic data is unchanged: $D270, $E676, $F2EC/$F2F4, $F34A, $F378 (no consumer, r3-a1 Q7).

## Round 5 update (commentary on checkpoint round5-pass-001)
- Supersedes the round-4 CheckPitCrush note: r3-a1 e6 failed because enemy bullets killed the waiting player
  (KilledAnimRight, hit flag), not because of the pit.  The bottom-floor pit is standable (PlayerStand
  @CheckOpenShaft).  The crush, @Bit0Window and both edge pushes executed in r4-a1 P1, which is artificial
  (invulnerability by clearing the hit flag, timed placement).  Still unexecuted: the linked-car remap $9C07 and
  the enemy pit-crush jumps $E8B1/$E974/$EC62 (P2's enemy boarded the car).  Natural reachability is not claimed.
- ElevFlags bit5 renamed from "called" to crush mark (TestElevCalled -> TestElevCrushMark).  It is set only by
  CheckRoofCrush ($9BAC, with bit6) and MarkCar ($9C44, bit6 cleared), and cleared after every CarUpdate ($C9DA).
  Bit6 is tested only at $CADD.  The CarUpdate effect is mechanical (alternating down/up steps, @AlternateStep,
  formerly @HalfSpeed).  "Holds the car on the squashed object" is a tentative reading, because the $CAE9 path
  has not run and the observed P1 crush had a negative velocity there.  The MoveDown/MoveUp label directions
  were not re-checked.
- The CheckWalkAhead/CarPositionClass codes now have exact windows in source.  Their game meaning (in, on or
  beside a car) remains tentative.  The car-below windows ($996B/$9996) and the link remap ($99A7) are unexecuted.
- Door scan: only runs when the one-shot idle animation completes.  Doors are objects 13-16, with floors in
  $F2-$F5 (ObjFloor declared 17 bytes).  Inside a door the player or an enemy cannot be shot: a bullet 8-15 px
  away on the side opposite the facing stops (BulletEnd).  The in-door window, both entry facings and the
  150-tick stay ran only in artificial r4-a1 P3.  The Right-press exit while facing left ($D887) and the enemy
  facing-right window ($D385/$D39C) are unexecuted.
- SndCmdSetSweep is used by the gameplay music (SoundSeq_17 $FD7A, SoundSeq_27 $FF54), about 1340 frames in.
  Whether other sequences use $F4 was not scanned exhaustively; the source does not claim "only".
- 2P loop: all branches ran in r4-a1 P4 with forced deaths, except the P1-alone dec/jmp $BC95.

## Round 6 update (commentary on checkpoint round6-pass-001)
- $F394-$F4DA is now structured by the map (R7-L1).  EnemySpawnXPtrs (renamed from EnemyDoorXTable) points
  to EnemySpawnXRecords, 10 records of 16 bytes indexed by SpawnCycle.  DoorXByFloor points to DoorXLists
  (5 lists, $F4B4-$F4BE).  The zero records for floors 0/24/31 match SpawnEnemy's refused floors.  Data_F4BF
  (28 B of $FF) stays generic; FillF4BD was dropped because $F4BD is a list terminator.
- SpawnEnemy's document-door rule was mis-stated before round 6.  The door's X is skipped, not used.
  The retry at $EFF9 is static (never executed).  The Temp0 = 1 test reads a stale scratch value on floors
  other than the player's.  WorkA1+1 is never cleared, so the skip compare may hit a stale X; this is
  mechanical reading only.
- Spawn Xs $20/$68/$90/$D8 on some floors 1-23 are not in SnapToDoorX's list.  They are probably doors that
  enemies leave but never re-enter.  This was not checked at runtime.
  Final update (r6-a1 B4): $20/$68/$90 are document-door Xs on the floors that use those records ($20 floor 15;
  $68 floors 13/22; $90 floors 13/18/22).  This assumes DoorFloor and ObjFloor use the same floor numbering, which
  SpawnEnemy's comparison implies; then they are exit-only doors for enemies.  $D8 (floors 16/17) matches no door X
  in any layout and remains unresolved.  The tile-geometry check was not finished (needs the ObjFloor<->FloorProgress
  mapping and a pixel offset).
- EnemyActionTable: the end at $F279 (80 B) or $F27A (81 B) is undecidable (R7-L2 b).  No index bound
  exists, and $F27A's value is in the action domain.

## Final acceptance update (commentary on checkpoint final-001)
- Map labels now follow the reviewed source names: 81 stale or generated map labels were replaced
  (AnimSeq_XXXX names, PtrTable_8628 -> MetaspriteTable, DispatchF953* -> SoundCommandTable/SndCmd*,
  EnemyDoorXTable -> EnemySpawnXPtrs, unlabelled named tables).  All 16 extra animation starts from the round-2 note
  now carry their source names in the map.  The only conflict was at $F2B6.  Its consumer is EnemyPose's shot path
  ($EC2F-$EC47), which loads $F2B6/$F2BC for right/left after SpawnBulletMid/Low.  So the source name
  EnemyDuckShootAnimRight is kept; the map's EnemyInCarAnimRight was a pre-round-4 routine name.
- The 9 generic blocks (Data_973A, Data_A281, Data_C55B, Data_D270, Data_E676, Data_F2EC, Data_F34A, Data_F378,
  Data_F4BF) stay unlabelled in the map and keep address-based names in source.
- MetaspriteOffsetLists: the unreached runs at $93CB/$93DF/$940D/$9453 start at the targets of the unused indexes
  5/7/10/13, so they are those indexes' lists.  Short runs at $93BD, $93F5 and $948F remain plain unread bytes.
- Data_973A ($973A-$973D) is consistent with the unread tail of MetaspriteAttrLists list 24 under the 16-byte pitch,
  but no read reaches it.  Data_A281's words are $A3E3 (ChrPayloadCopy) and $973E (DrawTileString), and nothing
  reads them.  Both notes are interpretations only; the bytes stay generic.
