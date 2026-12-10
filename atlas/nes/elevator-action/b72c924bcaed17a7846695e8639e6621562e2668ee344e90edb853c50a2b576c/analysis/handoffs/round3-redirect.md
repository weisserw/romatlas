# Round 3 redirect handoff (attempt r3-a1)

- Phase: redirect, round 3. Input checkpoint: round3-commentary-001 (map = round3-pass-001, sha256 e525d5c3...bfa3;
  game.asm cc9d402a...d0b5). This pass wrote research and lead records only. Map, source, ROM and binary are unchanged.
- Classification: 100.00% (40976/40976, 0 unknown). Code 19329 (Observed 17120, Static 2209), Data 13583, Image 8064.
- Attempt dir: analysis/redirect/r3-a1/. It holds attempt.json (questions Q1-Q7, static facts, methods, results, negatives,
  deferrals), provenance_upgrades.json, leads-before.json and tools/ (mon.py, probe.py, union.py, e1-e7 scripts).
  Traces and checkpoints are in traces/redirect-r3-a1/ (cov_*.json, cited snapshots only, 36 MB).
- Scenarios r3a1-e1..e8 were added to analysis/scenarios.json. All are artificial (RAM-patched).

## Method
Traced stepping runs at about 3 frames/s; untraced runs at about 33. mon.py runs untraced, polls enemy RAM every 5 frames and saves
per-chunk checkpoints with the seeded input and patches. It then replays only the windows around chosen events with tracing on.
The replay is deterministic.

## Findings (connected batch: enemy AI / car interactions)
1. Enemy jump action / Alt poses. EnemyDecide indexes EnemyActionTable at (F7>>1)+(X+F7+C)&3. The first code 3 is at $F25C,
   so F7>=94 is needed: BuildingNum>=6 at building start, or about 6.7 min in. This is static, natural reachability is not
   observed. With $F7 cycled 144..147 the following executed: @ActionJump $F14A, EnemyCarAnimRightAlt/LeftAlt, SpawnBulletLow
   $EC2C, EnemyInCarAnimLeft and the $ED3C car-boarding branch. That branch needs F7>=40.
2. Enemy shaft fall. The only entry is EnemyCrouch @CountDone $EBF0, when ObjCountdown,x reaches 0 before the think timer does.
   The counter has no enemy initialiser (only the unreferenced $EBF3 entry), so a slot naturally falls after about 256
   cumulative crouch frames. That is plausible but not observed. With the counter patched to 1 on the r2-a1 far-car snapshot,
   the enemy fell: EnemyFallShaft -> FallStep (below-screen and linked-car paths).
3. Crush contracts. CheckCarArrivedBelow carry = a roof rider (bit4) on a car at its top floor, pressed into the floor above.
   e4 drove EnemyCrushed (3 stages) and e5 drove PlayerCrushed -> PlayerLifeLost, each by writing ElevUpperLimit so the
   stopped car counted as at its limit.
4. Posed-enemy bullet hits ($D3AD, all 54 B): only the ducking shot (Down+B) hit either pose.
5. EnemyWait is reached only through EnemyWaitResume (the enemy is inside a car and EnemyDecide chooses a walk) and its own loop.
   It executed in e8. The enemy stairs exit $EB4F executed in e3b.
6. Naming conflict (commentary): EnemyDecide calls ObjAnimFlags bit0 duck and bit1 jump. But bit1 selects SpawnBulletLow (the
   lowest bullet offset) and the Alt car poses, and the player-bullet test labels bit0 @TargetJumping and bit1 @HitDuck.
   A screenshot was inconclusive, so this is unresolved.
7. Generic data ($D270, $E676, $F2EC/$F2F4, $F34A, $F378, $F394-$F4BC): no word reference, no immediate lo/hi pair, and no
   runtime enemy AnimStart value in these ranges. They stay generic, and the existing commentary notes are adequate.

## Ready leads (for one disassembly + commentary cycle)
- R5-L1 (medium): Static->Observed for 346 instructions / 828 bytes in 39 regions, all artificial. The exact runs are in
  provenance_upgrades.json. Cross-check: r1-a1 checkcov.py on traces/redirect-r3-a1/cov_*.json found 0 non-starts.
  Largest: $ECAB 118/121, $EE3D 162/195, $E23A 89/105, $E9F9 85/106, $D3AD 54/54, $EB4F 53/69, $ED3C 31/31.
  Static code would drop to 1381 bytes.
- R5-L2 (low): commentary items (a)-(e). These are the jump-action domain, the crouch-counter fall contract, the crush
  geometry, the bit0/bit1 naming conflict and the bullet-pose result.

## Residuals and deferrals (after R5-L1)
- Static code: 1381 B in 152 regions, mostly 1-3 byte branch stubs plus these:
  - AlignWithCar interior $9BDD rest + $9C44 (84 B). e6 was negative: the player dies when placed under a car on its bottom
    floor (cause not determined). An enemy version would need forged enemy positions. Deferred: failed premise.
  - Door-state bullet tests $D4EC (40) and $D385 (9). Needs a bullet to arrive while the target has ObjFlags bit1 set.
    Deferred: timing-dependent, low value.
  - 2P alone-loop remainder $BC1F/$BC6A (87), PlayLife $BED4/$C0A2 (58), CarPositionClass $9946-$99B6 (83),
    sound $F7B0/$F9EB (40). No new state contract was found and random-play gains were falling. Deferred on diminishing
    prospects, not shown to be unreachable.
- Generic data unchanged (above). EnemyActionTable end is still adjacency-only, because its read window $F22A-$F2AC overruns.
- R1-L1 CHR-resident routine is still blocked (TI-004).
- Rejection review: not needed. This is not a terminal handoff, since ready leads exist.

## Recommendation
A new disassembly/commentary cycle is warranted for R5-L1 and R5-L2. Toolkit: no new issues (TI-001..TI-007 unchanged).
