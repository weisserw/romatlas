# Round 2 / commentary handoff

Status: **FINISHED** (current-source readability complete; ROM classification unchanged and
incomplete: 1 byte unknown).

## Scope and checkpoint
Input checkpoint pass-003 (maps/current.json == analysis/state.json == maps/pass-003.json, sha256
5bf420ce...78fc), 262,159 / 262,160 classified. The map differed from the round-1 frozen baseline,
so the entire round-1 commentary was preserved at analysis/round-1/commentary/ (identical copy,
diff-checked) and commentary/ was prepared fresh (607 scaffold rows, baseline byte-identical).
Round-1 notes (commentary/notes/*.txt, keyed by bank + CPU address) were carried; pass-003 changed
only previously unknown bytes, so the carried render had 0 dangling notes and verified before edits.
Only records touching the 44 newly classified pieces, their callers/consumers and one concrete
naming defect were edited. All classified source in all banks is covered.

## Readability assessment
- New code fully named and commented: bank 4 Boss1UnusedPartAndDrop ($8631) and
  Boss1UnusedSpawnDrop ($9272); bank 6 GetMapMetatileAt return continuations in Obj09_Projectile,
  Obj0A_TileSensing (Obj0A_TileSensing_Sense), Obj0B_WallBouncer, Obj0F_BouncingShooter,
  Obj10_SpreadShot and MoveObjDir, plus new entries MoveObjDirNoClip1/MoveObjDirNoClip2
  ($9A11/$9A20); fixed ReadJoypadsOnce ($C00D) and DelayLoopY ($C0F1). Routine headers of the
  affected handlers no longer refer to "unclassified" code.
- All 34 stale "unknown" data notes rewritten (plus the 10 code pieces above) to their round-2 roles (sound streams/DMC records,
  metasprite frame tails, boss images, nametables, palettes, DMC sample, WhipSwingSounds);
  new labels Obj09Sprites, Obj0ADirFrames, Obj0AStepFrames, Obj0BSprites, HouseBoss1Tiles,
  HouseBoss4Tiles; PlayerFramesGun and HouseBossTilePtrs render as .word tables.
- Fixed defect: directions 1,3,5,7 are the four straight directions, not diagonals;
  Obj0B_DiagonalBouncer renamed Obj0B_WallBouncer and related texts corrected.
- 45 further pointer-immediate pairs now render as #<Label/#>Label (notes/60-ptr-immediates.txt).
- Metrics: 1,113 code labels, 0 fallback labels, 206 routines, 0 numeric RAM operands, 0 numeric
  ROM operands. review.json 607/607 rows reviewed, 1,288 units; editorial_audit pending (final gate).
- Bank 5 $8244 (phys 0x14254, 1 B): honest unknown note kept (no reference/fetch; leftover RTS vs filler).

## Verification
`python3 /root/romatlas/scripts/commentary.py verify .` -> ok, byte_identical true
(commentary/verification.json; game.asm sha256 7fff1395263c81c4d4ccfdd7f8c27806c95745d80cfed04ee34268d671f10d2f).
Reading copy refreshed: commentary/reading-after.asm. Final audit not run (reserved).

## Unresolved meanings
commentary/uncertainties.md "Round 2": purpose/owner of the unreferenced boss routine $8631/$9272,
ReadJoypadsOnce/DelayLoopY being leftovers, the on-screen meaning of Obj0A's solid-tile sequence,
SFX_BOUNCE naming, Obj0B's unused probe reset; round-1 items (ShotSlotIndex convention, duplicate
boss tables, tentative object/boss names, L-007 data semantics) remain.

## Leads
No new structural leads. Redirect may consider: bounded runtime check of Obj0A on a solid tile
(semantic only); $8244 still needs a reference or bounding format; L-006/L-007 unchanged.

## Toolkit
No new toolkit issues (TK-001..TK-003 unchanged).

## Resume point
None. Next phase: redirect (round 2).
