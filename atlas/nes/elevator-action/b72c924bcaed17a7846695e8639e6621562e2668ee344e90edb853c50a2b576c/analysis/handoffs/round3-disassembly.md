# Round 3 disassembly handoff

- Checkpoint: round3-pass-001 (maps/round3-pass-001.json, generated/round3-pass-001, analysis/round3-pass-001-verification.json:
  ok, byte_identical true, map sha256 e525d5c3...bfa3). State analysis/state.json (799 regions, 225 labelled); maps/current.json exported;
  map.validate ok. Pre-pass state backup: analysis/round3/state-before-round3.json. Input: round2-commentary-001 (same map as round2-pass-001).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Code 19329 (Observed 17120, Static 2209), Data 13583, Image 8064.
- Per bank: header data 16; PRG0 code 3493 (obs 3179) / data 4699; PRG1 code 3629 (obs 3469) / data 4563; PRG2 code 6705 (obs 5992) / data 1487;
  PRG3 code 5502 (obs 4480) / data 2690; CHR image 8064 / data 128. 0 unknown everywhere.
- Tools: analysis/round3/ (daemon.py/cl.py socket /tmp/ea_b72c_r3d.sock, util.py, r3_tables.py + r3_tables_plan.json, r3_provenance.py + r3_provenance_result.json).
- Commentary was not touched (commentary/ unchanged; before/game.asm is still frozen at round2-pass-001).

## Lead outcomes
- R3-L2 verified: 16 shared-tail sequences + LampDarkPalettes are now labelled Data regions (lengths re-parsed, pointer loads found for all 16).
- R4-L1 verified: exact sub-regions for $E61D, $9CA1, $D187 and $F1E3. EnemyActionTable's 80-byte end ($F279) is inferred only from the
  next table start: its read window reaches $F2AC, so no index-domain proof exists (stated in the region evidence).
- R4-L2 verified: 315 instructions / 726 bytes Static->Observed in 32 regions. Natural only for $9E5A-$9E7D (c2 demo abort, 36 bytes);
  the others are artificial (RAM-patched) and say so.
- R4-L3 passed to commentary (text corrections). Region-level facts are now in the map evidence, not called unused/dead:
  $E62F and $F27A are not read by their hop consumers; $D270-$D275 has no reference found (generic, role not established);
  FloorScrollY/FloorNametableBit entries 31..39 (9) are not read by the 0..30 consumer.

## For the commentary worker: label / region changes to adapt to
Re-prepare from round3-pass-001 and re-apply commentary/tools/ann/ (annotate.py); the generated listing has new region splits.
Data (all Static, new region starts):
- $9CA1 FloorShaftTable, $9D41 ShaftXRange, $9D57 ShaftCenterX: same names as commentary, now separate regions (was one $9CA1-$9D61 block).
- $D187 block split: LampTileRow $D187-$D189 (NEW name; commentary called $D187 ShaftTileData), CarStripPtrs $D18A-$D193 (NEW; was
  ShaftTileData+3), LinkedCarStripPtrs $D194-$D19D (NEW; was ShaftTileData+13), ShaftTileRows $D19E-$D26F (NEW; was ShaftTileData+23;
  ShaftTileData+35 = ShaftTileRows+12 = $D1AA), unlabelled generic $D270-$D275, FloorVramTable $D276-$D2B5 (same name).
  Decide whether to keep ShaftTileData as an alias or rename operands (lines using ShaftTileData+3/+13/+23/+35 and QueueLampTile).
- $D6BE LampDarkPalettes: map label now matches commentary.
- $E61D block split: JumpArc $E61D-$E62E (same), HopArc $E62F-$E631 (NEW; the $E09F operand JumpArc+18 is HopArc; generator
  prints it raw as $e62f), CarBobTable $E632-$E639 (same name, now 8-byte region), RiderBitMasks $E63A-$E63E (NEW region; the commentary
  operand base RiderBitMask $E633 now lies inside CarBobTable: express as RiderBitMasks-7 or keep a mid-region alias),
  RiderClearMasks $E63F-$E643 (NEW; operand base RiderClearMask $E638 = RiderClearMasks-7, also inside CarBobTable).
- $F1E3 block split: DecisionTimeTable $F1E3, FloorStairLeft $F1EA, FloorStairRight $F20A, EnemyActionTable $F22A-$F279,
  EnemyHopArc $F27A-$F27D, EnemyStairsAnimRight $F27E-$F281 (all same names as commentary, now region starts).
- 16 sequences, now map labels equal to the commentary names: StairsAnimRight $E6A2, FallAnimRight $E6E0, FallAnimLeft $E6E6,
  CrushAnimRight $E6EC, KilledAnimRight $E70A, ShootAnimRight $E73E, DoorLeaveAnimRight $E75C, DoorEnterAnimLeft $E76A,
  DoorLeaveAnimLeft $E77C, EnemyStairsAnimRight $F27E, EnemyInCarAnimRight $F2B6, EnemyFallAnimRight $F2C2, EnemyFallAnimLeft $F2C8,
  EnemyCrushAnimRight $F2CE, EnemyKilledAnimRight $F31A, EnemyDoorAnimRightSide $F366-$F377.
- NEW separate generic region $F378-$F385 (was the tail of $F366-$F385).
- Evidence text updated (same extents): FloorScrollY, FloorNametableBit (9-entry tail), generic $E676, $F2EC, $F34A.
Code (provenance splits only; no kind change, labels/comments kept on the first piece; new region headers at split points):
- Whole region Static->Observed: $9864, $98EC, $98FA, $9A48, $9A66, $9C9B, $9E5A (natural), $A4CE, $A6A5, $C8BE, $C93E, $CC5C, $CD73,
  $CD97, $CF33, $D9C9, $DA31, $DC1F, $DC52, $E995, $EFC1, $F09B, $F136.
- Split at: $98CC; $9BAC; $9BCF/$9BD6/$9BDD; $9C8A/$9C8E; $BC1F/$BC45/$BC6A/$BC9B; $D77A; $DC80/$DC8A; $DCDE/$DCE1/$DCEB/$DCEE/
  $DCF8/$DD11/$DD16/$DD2C/$DD31/$DD37; $E191/$E19B/$E1B1/$E1B7/$E1E1/$E1E9/$E21C/$E221/$E22F/$E238/$E23A
  (full run list in analysis/round3/r3_provenance_result.json). Commentary "Static"/"not observed" wording for shaft fall, stairs exit,
  2P out-of-lives/GameOver and demo abort should be updated (artificial except demo abort).

## Gameplay
Not driven this pass: round-2 gains were falling (77 -> 36 opcodes per ~8 min run) and the remaining Static code needs AI-state RAM contracts.
Recorded in analysis/scenarios.json notes.

## Unresolved / next
- Static code 2209 bytes: EnemyFallShaft $EE3D (recipe in round2-redirect.md), enemy car anim $ECAB, EnemyWait $E9F9, bullet duck/jump hits
  $D3AD, unobserved sub-runs of PlayerFallShaft/stairs/2P loop. Redirect work.
- EnemyActionTable extent (adjacency only). Generic remainders $D270-$D275, $E676, $F2EC-$F2FB, $F34A-$F357, $F378-$F385, $F394-$F4BC.
- CHR payload R1-L1 (TI-004).
- Toolkit: no new issues found this pass (TI-001..TI-007 unchanged; analysis/toolkit-issues.md).
