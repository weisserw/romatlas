# Round 4 commentary handoff

- Phase: commentary, round 4.  This was a single pass and it is complete for the current source.
- Input checkpoint: round4-pass-001 (maps/current.json = maps/round4-pass-001.json, sha256 2f2a8aa3...629b).
  The map changed from the round-3 baseline (provenance only), so the whole round-3 commentary was archived first.
  The archive is analysis/round-3/commentary/ (diff -r identical copy), and the moved original is also kept at
  scratch/commentary-round3-premove/.  commentary/ was then re-prepared (839 regions, byte-identical).
  The round-1 and round-2 archives were not touched.
- Fresh checkpoint: round4-commentary-001.  Files: maps/round4-commentary-001.json, generated/round4-commentary-001,
  analysis/round4-commentary-001-verification.json (ok, byte_identical true).  The map is unchanged from round4-pass-001.
- Commented source: commentary/source/game.asm (sha256 73bff3f238973cd47809a48df9389fab83a8e2a6c0ec44ff1b3e54ca8d461540).
  A fresh `commentary.py verify` gave byte_identical true.
- Reading copy: commentary/reading-after.asm, refreshed at handoff.
- To reproduce: run `python3 commentary/tools/annotate.py`, then `python3 commentary/tools/review.py`.
  The edit script for this round is analysis/round4/r4_commentary_edits.py; the ann/*.txt files now hold the result.

## Scope / readability assessment
- Classification is unchanged at 100.00% (40976/40976).  Code 19329 (Observed 17948 / Static 1381), Data 13583,
  Image 8064.  The map was not modified.
- All classified source is covered.  Round-3 names, comments and review credit were carried by address.  The
  instruction-level diff to round 3 contains only the intended symbol renames, so no stale assembly remains.  All 40
  new split points were checked and no comment block was cut off from its code.  0 raw absolute or branch operands
  remain.  The only address labels left are the 8 generic Data_XXXX blocks, each with a note.
- Provenance wording: routines that ran only in RAM-patched r3-a1 scenarios now say "executed only in an
  artificial (RAM-patched) run" and do not claim natural reachability.  They are CheckRoofCrush, CheckPitCrush,
  PlayerCrushed, the FallStep paths, EnemyRide, the EnemyStairs end, EnemyAtShaftEdge/EnemyFallShaft,
  EnemyCrushed, EnemyPose prone parts, SetEnemyPoseAnim, EnemyHop, the EnemyCheckShaft board branch, the
  CheckJumpKick hit and the EnemyDecide prone action.  The file intro explains that "Observed" can mean
  artificial only.
- review.json: 839/839 entries reviewed (review_round 1: 365, 2: 125, 3: 190, 4: 159) and 997 units.
  editorial_audit is intentionally pending.
- Gate (readable explanations and consistent symbols across all currently classified source): MET.

## R5-L2 consumed
- (a) EnemyDecide: the prone (old "jump") action needs $F7 >= 94.  That means BuildingNum >= 6 at building start,
  or about 6.7 minutes of play.  This is static reasoning; the action was observed only with $F7 patched.
- (b) EnemyAtShaftEdge (was EnemyCrouch): it is entered on an open shaft ahead.  When the think timer runs out the
  enemy turns.  When ObjCountdown hits 0 the enemy falls.  There is no enemy initialiser (the $EBF3 entry that would
  set $1E is unreferenced), so a fall after about 256 cumulative logic frames is plausible but unobserved.
- (c) CheckRoofCrush (was CheckCarArrivedBelow) handles a roof rider on the car's top floor pressed into the floor
  above.  CheckPitCrush (was AlignWithCar) handles a car descending onto an object in its bottom-floor pit, with a
  6 px push-out within 4 px of the shaft edges.
- (d) Resolved from code.  Bit0 is the duck pose: its hit box equals the ducking player's (14 px), and it uses
  sprite $36.  Bit1 is the prone pose: an 8 px by 32 px hit box, the lowest bullet, and flat sprite $3E (8x24, on
  the base line).  "Jump" was wrong.  "Lying flat" is tentative because the sprites were not rendered.  Labels and
  the duplicate names were renamed (see commentary/progress.md for the full list, e.g. ClearPoseBits, @ActionProne,
  @TargetDucking/@HitProne, SpawnBulletHigh/Mid/Low, EnemyPose, EnemyRide, EnemyCarChaseStart).
- (e) TaskEntry_10 states the hit-box heights.  Standing shots (14 px) miss both poses and only the ducking shot
  hits them, consistent with e7.  TaskEntry_12's second box is the in-door state, not "jumping".

## Unresolved
- Natural reachability of all the artificial-only paths above.  CheckPitCrush interior/MarkCar ($9BFD-$9C51) is
  still static because e6 failed.
- Why the prone loop alternates sprite $3E with the duck sprite $36.
- Unchanged from earlier rounds:
  - The EnemyActionTable end and the BuildingRowIndex/BuildingAttrRows ends rest on adjacency only.
  - Generic data $D270, $E676, $F2EC/$F2F4, $F34A, $F378, $A281, $973A and the $C55B tail.
  - The meanings of documents, lamps and the getaway car stay tentative.
  - The effect of the CompareWithCarY slip has not been measured.
- Static code: 1381 B remains, and is redirect work if wanted (see round4-disassembly.md).

## Leads / toolkit
- R5-L2 consumed (analysis/leads.json: attempt and pass record).  No new leads.
- Toolkit: no new toolkit issues found (TI-001..TI-007 unchanged, analysis/toolkit-issues.md).
