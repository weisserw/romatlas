# Final editorial audit (commentary on checkpoint final-001)

Date: 2026-12-09.  Mode: final editorial acceptance.  This audit reused the review credit carried from
round 6 (852/852 regions, 1009 units).  It addressed the known issues (leads R8-L1 and R8-L2) and ran
mechanical sweeps over the whole current source.  It was not a full reread.

## Scope
- commentary/source/game.asm (15487 lines) is the only source file.  Annotations come from tools/ann/*.txt
  through tools/annotate.py.  review.json is filled by tools/review.py.
- The portable/internal map labels in analysis/state.json and maps/current.json are compared with the source labels.
- uncertainties.md was also checked.

## Map/source label reconciliation (R8-L2)
- Mechanism: the toolkit's supported RPC.  analysis/final/relabel.py calls map.annotate with an existing id, changing
  the label only.  It then calls map.validate, map.save and map.export.  `store validate` passed.  A fresh checkpoint
  final-001 was made and is byte-identical.
- 81 labels changed and nothing else changed.  Kinds, bounds, provenance, evidence and views are untouched (checked
  against analysis/final/state-before-final.json).  The 9 generic Data_XXXX blocks stay unlabelled.
- Conflict resolved: $F2B6.  Its consumer is EnemyPose's shot path ($EC2F-$EC47), which loads $F2B6/$F2BC for
  right/left after SpawnBulletMid/Low.  So it is EnemyDuckShootAnimRight; the map name came from the pre-round-4
  routine name EnemyInCar.
- labeldiff.py now reports only the 9 generic blocks.
- Commentary handling: the map changed, so the whole round-6 commentary was preserved at analysis/round-6/commentary/
  (diff -r identical).  commentary.py prepare was re-run from final-001 (852 regions, byte-identical).
  source/game.asm, tools/, review.json (scaffold id/offset/length/kind identical; only phase1 label metadata differs),
  uncertainties.md and progress.md were carried over.  annotate.py reproduces the carried game.asm exactly from the new
  before/ listing.

## Checks performed
1. Raw absolute or branch operands in instructions: 0.
2. Placeholder labels (gen_/Sub_/L_/AnimSeq_/PtrTable_/Dispatch*, mechanical @loop/@skip): 0.  The only exceptions are
   the 9 deliberate Data_XXXX generic blocks, and each has a note.
3. Old names in prose: only as explicit "called X before round N" history (EnemyInCar, EnemyDoorXTable, AlignWithCar,
   CheckCarArrivedBelow, EnemyCrouch, EnemyWait*, TestElevCalled, SpawnBulletDuck).
4. CamelCase words in comments that are not defined symbols: every hit was checked.  Three were fixed (below).  The
   rest are history names, wildcards such as DoorEnterAnim*/LogoStrip1..11, or Lo/Hi pair stems (CameraY, ObjWorldY).
5. Execution wording vs provenance: every comment sentence that claims non-execution and cites an address was
   checked against that region's Observed/Static header, and the reverse check was run too.  One mismatch was fixed.
6. The instruction-level diff to round 6 is empty; only comments changed.  Fresh verify and audit are byte-identical.

## Findings fixed
- EnemyCrushed header: the non-executed pit-crush jumps were listed as $E8B1, $E974, $EC62.  $EC62 is the Observed
  `jsr CheckPitCrush`; the Static jump is at $EC67.  Corrected.
- NmiOverlaySprites note: "OverlaySelect" is not a symbol.  It now says a nonzero CurrentPlayer picks the second template.
- ReadPad header: the placeholder JoyNHeld/JoyNEdgeA became Joy1Held/Joy1EdgeA (pad 0) and Joy2Held/Joy2EdgeA (pad 1).
- DrawCarIfVisible header: "CarStripTables" became CarStripPtrs / LinkedCarStripPtrs (the tables SelectCarStrip uses).
- R8-L1 notes added:
  - MetaspriteOffsetLists: the unused-index lists for indexes 5/7/10/13.
  - MetaspriteAttrLists: the 8/16-byte pitch.
  - Data_973A: consistent with the unread tail of list 24, but stays generic.
  - Data_A281: its words are the addresses of ChrPayloadCopy and DrawTileString, with no consumer.
  - EnemySpawnXRecords, SpawnEnemy and SnapToDoorX: $20/$68/$90 are document-door Xs, so these are exit-only doors
    for enemies (this assumes DoorFloor numbering = ObjFloor numbering).  $D8 is unresolved.
  - uncertainties.md updated.

## Remaining explicit uncertainties (documented in source and uncertainties.md)
- 970 B of Static-only code in 143 regions: the structure is accepted, but no execution was observed (rare conditions).
- EnemyActionTable end: 80 or 81 bytes; the bytes are data either way.
- 9 generic data blocks with no consumer, each with a note.
- CHR-resident routine $1670-$16EF runs from RAM but is stored as CHR data, because TI-004 means the map cannot
  represent it.  Its semantics are commented at RunChrPayload/ChrPayloadCopy.
- $D8 spawn X (floors 16/17); DoorFloor/ObjFloor numbering equivalence is inferred from code, not tested at runtime.
- Animation Right/Left names come from facing tests; the sprite content was not decoded visually.
- No ending or credits code exists (BuildingNum is uncapped; see analysis/handoffs/round5-redirect.md), so no
  ending milestone can be reached.

## Completion assessment
The editorial audit is complete: all 852 regions and 1009 units are reviewed, readability standards are met
across the current source, and the source is byte-identical.  Whole-ROM classification is a separate matter;
see analysis/handoffs/final-acceptance.md for the contract assessment.
