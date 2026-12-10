# Investigation ledger

## Round 1 disassembly (2026-12-08)

Checkpoint: maps/round1-pass-003.json (generated/round1-pass-003, analysis/round1-pass-003-verification.json).
Rebuild recipe: start analysis/round1/daemon.py (wraps `python3 run.py serve`), then
`python3 analysis/round1/build_map.py analysis/round1 --apply` (inputs: data_regions.json,
extra_roots.json, labels.json, traces/round1/cov_*.json). It clears the map, adds data barriers,
runs analysis.discover_context (max_instructions=100000, prg_banks [0,1,2,3]) and annotates code
runs split by observed/static status and at labeled entries.

### Program structure found
- Reset $8000, NMI $8081 (IRQ vector also $8000). Cooperative task scheduler at $82F0: 26 task
  slots (x=2..$34) with status bytes $02,x, saved SP $03,x, timers $38,x; TaskStart $8224 seeds a
  task stack from TaskStackTops ($83CB) and TaskEntryTable ($8401, entry-1 for RTS); TaskExit
  $8266 (no return), TaskKill $826F, TaskSleep $8280, TaskYield $82A3, suspend/resume $82B8/$82D4.
- Task entries resolved statically: 26 (x=2..$34). Slot $36 is not a task: $8437 starts OAM data
  and the scheduler's x=$36 status byte aliases timer $38 (rejected bogus root $9919, which overlapped
  `beq` at $9918).
- One indirect jump: jmp ($00B5) at $F953 via the 16-entry table $F956 (index and #$0F), first target
  $F976 = table end.
- Hidden CHR payload: $A26E/$A3E3 copies PPU $1670-$176F to RAM $0200 and calls $0201; RAM code
  draws two tile strings via $973E (title copyright lines). Classified Data (TI-004).

### Classification method and checks
- Static discovery from 2 vectors + 26 task entries + 16 dispatch targets + 8 extra fragment roots:
  8742 instructions / 19329 bytes, no overlaps, only diagnostic = indirect jump (resolved) and the
  $F608 data barrier.
- No-return calls: all 19 `jsr TaskExit` fallthroughs reviewed; 17 fall into task entries or branch
  targets, $E2D0 (clc/rts) kept as unreferenced code fragment, $F608 is data (barrier).
- Unofficial/BRK opcodes in the static set: none after fixes.
- All 6348 observed ROM opcode addresses (12 scenario coverage files) lie inside static code; none in
  data regions. Observed code 13821 bytes; static-only code 5508 bytes.
- Every remaining gap was inspected (refs, hexdump, JSR/JMP-to-known-entry scan: 0 hits in all large
  gaps except 2 coincidental byte patterns in $F1E3-$F4BC) and classified as generic Data with
  consumer notes (analysis/round1/data_regions.json). Uniform $FF runs $F4BD-$F4DA and $FFDA-$FFF9
  are generic data (the latter is used as a blank-string source; fill role not asserted).

### Leads (analysis/leads.json)
- R1-L1 CHR payload representation/semantics; R1-L2 unreferenced fragments $85FB,$8618,$8620,$D099,
  $E2D0,$EBF3,$EF4A,$F029; R1-L3 semantic splitting of big data blocks; R1-L4 $A281-$A284 island;
  R1-L5 unvisited gameplay milestones; R1-L6 static-only code (tasks $1A,$2C,$2E,$30,$32 unobserved).

### Rejected / superseded
- Root $9919 (task slot $36): rejected, operand byte of `beq $9931`; slot $36 entry bytes are OAM data.
- Scenarios s1/s5 (button/pressed input form): superseded; inputs were ignored (TI-006).

## Round 2 disassembly (checkpoint round2-pass-001)

- R2-L1 verified: provenance split, analysis/round2/r2l1_provenance.py -> analysis/round2/r2l1_result.json. No kind changes; 0 contradictions.
- R2-L2..R2-L6 verified: analysis/round2/r2_tables.py (plan analysis/round2/r2_tables_plan.json). Extents taken from redirect r1-a1 proofs
  (re-run identical). Ends of BuildingRowIndex and BuildingAttrRows are adjacency-inferred only (stated in evidence).
  Non-sequence bytes in $D6B4/$E61D/$F1E3 stay generic data, with consumers listed.
- Gameplay g1/g2 (analysis/round2/g1_play.py, traces/round2/): 113 new opcodes; applied via analysis/round2/g_provenance.py.
  Remaining Static code 2935 bytes (largest: $E174 PlayerFallShaft 303, $EE3D EnemyFallShaft 195, $DC94 PlayerStairs part 193,
  $BC12 2P loop part 153, $9BC5 AlignWithCar 125). Targeted RAM setups (shaft falls, stairs) would reach them; this is provenance only.
- New: $F0CC/$F0CD executed in natural g2 run (R3-L1), so the R1-L7 conclusion holds only for an active player.
- Remaining unknown bytes: none.

## Round 3 disassembly (checkpoint round3-pass-001)

- R3-L2 verified: 16 shared-tail animation sequences re-parsed to $FF (lengths match r2-a1), pointer-load sites found for all 16;
  LampDarkPalettes $D6BE-$D73D (4x32) labelled. analysis/round3/r3_tables.py, plan analysis/round3/r3_tables_plan.json.
- R4-L1 verified: $E61D, $9CA1, $D187 split exactly by consumer index domains; $F1E3-$F27D split, but EnemyActionTable
  $F22A-$F279 keeps an adjacency-only end (read window reaches $F2AC; no index-domain proof). Stated in its evidence.
- Region-level facts recorded honestly (not called unused/dead): $E62F and $F27A are not read by their hop consumers (they appear
  only as base operands); $D270-$D275 has no reference found (generic data, role not established); FloorScrollY/FloorNametableBit
  entries 31..39 are not read by the 0..30 consumer. Generic sequence-shaped remainders $E676, $F2EC-$F2FB, $F34A, $F378 kept generic.
- R4-L2 verified: 315 instructions / 726 bytes Static->Observed in 32 regions (0 non-starts over 5942 ROM opcode offsets);
  natural only for $9E5A-$9E7D (c2 demo abort), others artificial. analysis/round3/r3_provenance_result.json.
- No gameplay this pass (diminishing returns; AI-dependent targets need redirect RAM contracts). Remaining unknown bytes: none.

## Round 3 redirect (attempt r3-a1)
- Method: untraced monitor plus deterministic traced replay of event windows (analysis/redirect/r3-a1/tools/mon.py). Tracing is about 10x slower.
  All r3-a1 runs are artificial (RAM-patched).
- Reached: enemy jump action and Alt car poses (difficulty byte $F7 patched to 144..147), enemy shaft fall (enemy crouch counter
  ObjCountdown patched to 1), enemy and player roof crush (ElevUpperLimit patched), posed-enemy bullet hits (only Down+B hits),
  EnemyWait inside a car, enemy stairs exit.
- Static facts: @ActionJump needs F7>=94 (BuildingNum>=6, or about 6.7 min of play). The enemy ObjCountdown has no initialiser
  (only the unreferenced $EBF3 entry), so a fall comes after about 256 cumulative crouch frames. The CheckCarArrivedBelow carry
  means a roof rider at the car's top floor is crushed against the floor above.
- Negative: player placed under a car on its bottom floor dies within 30 frames, so the AlignWithCar interior ($9C44) was not
  reached. Generic data: no word or immediate-pair reference for $D270/$E676/$F2EC/$F2F4/$F34A/$F378/$F394.
- Leads R5-L1 (828 B Static->Observed, 39 regions) and R5-L2 (commentary, including the ObjAnimFlags bit0/bit1 naming conflict).
  Remaining Static after R5-L1: 1381 B. Details: analysis/redirect/r3-a1/attempt.json, analysis/handoffs/round3-redirect.md.

## Round 4 disassembly
- R5-L1 applied: 828 B / 346 instructions Static->Observed in 39 regions from the r3-a1 artificial (RAM-patched) scenarios
  (e1 high-difficulty $F7, e2 enemy ObjCountdown, e3 stairs, e4/e5 ElevUpperLimit crush, e7 posed-target shots, e8 EnemyWait).
  Natural reachability is not claimed; the static reachability facts are in analysis/redirect/r3-a1/attempt.json. Off-start coverage hits: 0.
- Remaining Static code 1381 B (PRG0 261, PRG1 160, PRG2 609, PRG3 351). The residual list is in analysis/handoffs/round4-disassembly.md.
  Remaining unknown bytes: none.

## Round 5 disassembly
- R6-L1 applied: 411 B / 187 instructions Static->Observed in 27 regions (20 whole) from r4-a1 artificial (RAM-patched) scenarios
  P1 pit crush/edge push, P3 door entry/in-door bullet window, P4 2P lives loops, P5 restart beside door, P6 SentBackUp tail,
  P7 SndCmdSetSweep, P8 jump toward shaft (CarPositionClass). Off-start coverage hits: 0. Natural reachability not claimed.
- Remaining Static code 970 B (PRG0 136, PRG1 49, PRG2 466, PRG3 319); residuals in analysis/handoffs/round5-disassembly.md.
  Remaining unknown bytes: none.

## Round 6 disassembly (round6-pass-001)
- R7-L1 applied (static, no runtime): $F394-$F4DA re-verified independently (analysis/round6/r6_apply.py asserts). Consumers:
  SpawnEnemy @PlaceEnemy ($EFD7-$EFEF pointer setup, lda (PtrB),SpawnCycle at $EFF3; SpawnCycle written only by NextSpawnCycle $EF54, &15)
  and SnapToDoorX ($F06C, $FF-terminated scan). New Data regions: EnemyDoorXTable $F394/64 (32 words), EnemySpawnXRecords
  $F3D4/160 (10x16, zero records = floors 0/24/31), DoorXByFloor $F474/64 (32 words), DoorXLists $F4B4/11 (5 lists; $F4BD/$F4BE
  consumed), generic $FF run $F4BF/28. Stale evidence on old $F394 region (mentioned $F1E3-block tables) removed with it.
- Bounded check (analysis/round6/codescan.py, codescan.out): code absolute/indexed operands and lo/hi immediate pairs pointing into
  any offset of the 19 generic PRG Data blocks. All hits are consumers already described in region evidence ($A240, $A348, $A3F9,
  $BDB5, $BE15, $C2F1, $D0CD, $F0E1, $FFDA, the new $F394/$F474) or coincidental byte pairs (e.g. two `lda #$F2` stores to $74
  forming "$F2F2"). Together with r5-a1 wordscan (Data words), no new consumer for $D270, $E676, $F2EC, $F34A, $F378, $A281,
  $973A, $C55B, $F4BF. Remaining unknown bytes: none.
