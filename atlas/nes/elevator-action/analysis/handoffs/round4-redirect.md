# Round 4 redirect handoff (attempt r4-a1)

- Phase: redirect, round 4. Input checkpoint: round4-commentary-001 (map = round4-pass-001, maps/current.json sha256
  2f2a8aa3...629b; game.asm 73bff3f2...1540). This pass changed research and lead records only. Map, source, ROM and
  binary are unchanged.
- Classification: 100.00% (40976/40976, 0 unknown). Code 19329 (Observed 17948, Static 1381), Data 13583, Image 8064.
- Attempt dir: analysis/redirect/r4-a1/. It holds attempt.json (P1-P8: question, prior result, changed fact, recipe,
  result, evidence; deferrals), provenance_upgrades.json, leads-before.json, logs/ and tools/. Coverage and the cited
  snapshot are in traces/redirect-r4-a1/ (8 MB).
- Scenarios r4a1-p1..p6 were added to analysis/scenarios.json. All of them are artificial (RAM-patched).
- Scratch: the old uncited .out/.py files from rounds 1-3 were deleted. The 2P logs were kept in r4-a1/logs/, and so was the
  r2-a1 c3d log as a reference. scratch/ is now empty. Disk has 27 GB free.

## Key method change
The reused trick is artificial invulnerability: clear the player's hit flag (ObjFlags+7 bit0) while waiting. The
other change is to run untraced and turn tracing on only around the event, because traced stepping manages about 2.5 fps
on 1 CPU.

## Findings
1. CheckPitCrush was reopened with a corrected premise. In r3-a1 e6 the deaths were enemy-bullet kills (KilledAnimRight
   $E70A, hit flag set), not falls. The bottom-floor pit can be stood in: PlayerStand @CheckOpenShaft does not fall when
   ElevBottomFloor == ObjFloor. With timed placement (car 2 px above), the centre case ran MarkCar -> PlayerCrushed ->
   CrushStep pit branch. The edge cases push X 6 px outside ShaftXRange. With hit bit0 set, the run went through
   @Bit0Window. The enemy edge push also ran. The enemy crush jmps did not run, because the enemy boarded the car instead.
2. Doors. The scan runs only when the one-shot idle anim completes, which happens after a turn. Objects 13-16 keep their
   door floor in $F2-$F5. A $9E door was entered facing left, the player stayed 150 ticks and then left. The enemy-bullet
   in-door window $D4EC ran for both facings (40/40 B).
3. 2P loop. r2-a1 c3d wrote LivesCounter=0 before every kill, so only the out-of-lives branches could run. Plans k/0 per
   kill ran P1->P2, P2 with lives, P2 out -> P1 alone, and P1 out -> P2 alone with lives.
4. PlayLife restart beside a pending door ($BED4) and the SentBackUp tail ($C0A2) both ran. The tail ran by resuming the
   r1-a1 a4 snapshot, which had stopped mid-scroll.
5. SndCmdSetSweep ($F4) is used by the gameplay music (sounds $18/$27, at $FD7A/$FF54), about 1340 frames into the tune.
   It executed after an uninterrupted pass. Earlier traced windows were too short.
6. CheckWalkAhead's car branch $9946 and parts of CarPositionClass ran when jumping toward shaft 0 with car 0 at 3 heights.

## Ready leads (one disassembly + commentary cycle)
- R6-L1 (medium), provenance: 187 instructions / 411 B in 27 Static regions (13 whole) move to Observed, all of it
  artificial. union.py and checkcov.py found 0 non-starts. Static code drops 1381 -> 970 (PRG0 136, PRG1 49, PRG2 466,
  PRG3 319).
- R6-L2 (low), commentary: items (a)-(e). These are the corrected e6 statement, the door-scan contract and the $F2-$F5
  door floors, "$D4EC never executed" (now stale), the sweep command's use, and the 2P loop explanation.

## Residuals and deferrals (after R6-L1)
- Static code: 970 B in 142 regions, mostly 1-3 byte branch stubs. The obvious ones were tried or deferred:
  - Enemy pit-crush jmps $E8B1/$E974/$EC62, the linked-car remap $9C07 and the $CAE4 rest (16 B). This needs a
    walking-state enemy timed into the 26 px window. The P2 enemy boarded instead.
  - $D385 (9 B): an enemy facing right inside a door while a player bullet is live. Short and timing-dependent.
  - $F7B0 (24 B): all 6 sound slots busy when a new request arrives. No observed state had more than 2-3 busy slots.
  - Other rare branches, largest $EAFD 33, $EBAC 30, $E036 27, $CD4B 27, $9967 25, $DCF8 25, $A2F8 23. Each is a separate
    condition. All bytes are already classified Code, so the gain would be provenance only, and the cost per byte is rising
    (P4 took about 1 h for 81 B).
- Generic data is unchanged ($D270, $E676, $F2EC/$F2F4, $F34A, $F378, $F394-$F4BC and the others listed in state.json).
  The r3-a1 Q7 inspection is reused: no word or immediate reference, and no runtime AnimStart in range. EnemyActionTable's
  end is still adjacency-only, because its read window overruns.
- R1-L1: the CHR-resident routine is still blocked by TI-004.
- Rejection review: not required. This is not a terminal handoff, since ready leads exist. If a later redirect ends
  terminally, start from attempt.json "deferred" and this list.

## Recommendation
Run a new disassembly/commentary cycle for R6-L1 and R6-L2. Toolkit: no new issues (TI-001..TI-007 unchanged).
