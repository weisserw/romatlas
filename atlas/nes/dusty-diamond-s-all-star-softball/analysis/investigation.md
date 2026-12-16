# Investigation ledger

## Round 1 - disassembly pass-001 (2026-12-08)

Game: Dusty Diamond's All-Star Softball (NA, Broderbund 1990; internal title
"SOFTBJLL TENGOKU"). MMC1 (SNROM-style), 128 KiB PRG (16 x 8 KiB), 128 KiB CHR.

### Banking model (evidence)
- Reset stub $C001 writes MMC1 control $1C (PRG mode 3: $8000 switchable 16 KiB,
  $C000-$FFFF fixed to the last 16 KiB = PRG banks 14/15; 4 KiB CHR mode) and PRG reg 0.
- The only PRG-switch code is FarCall $E2E5 (Y = 16K bank, X = 2*function index):
  pushes the caller's bank id (`lda $8000`), switches, `jsr $804C`, restores the caller
  bank. Searched all banks for other writes to $E000-$FFFF: only reset stubs (and
  operand-coincidences). $E331 writes the control register (always via the $80 reset
  write); all observed contexts have [2b,2b+1,14,15] with b = 16K bank.
- Every 16 KiB bank: byte 0 = bank id; $8001-$804B = byte-identical copy of the reset
  stub; $804C = dispatcher `lda $8059,x / lda $805A,x / jmp ($24)`; $8059 = jump table;
  last 6 bytes = vectors (switched banks: $D5C4/$C001/$D7D2; fixed: NMI $D4F9, RESET
  $C001, IRQ $D707 = RTI).
- Jump table extents: each table ends exactly where the lowest code target starts
  (bank0 14, bank1 21, bank2 12, bank3 11, bank4 17, bank5 21, bank6 11 entries).
- Fixed $FF00 = table of `jmp` vectors (fixed-bank API); fixed $EEC5-$EFFF = far-call
  trampolines `ldx #i / ldy #b / jmp $E2E5`; switched banks call `ldx/ldy/jsr $FF09`.

### Method
- Observed: trace aggregates from scenarios S1-S5 (traces/pass-001/obs_*.json.gz),
  16,736 distinct observed instruction starts (some only after artificial RAM patches;
  those regions carry a separate evidence string).
- Static: own bounded 6502 traversal (analysis/pass-001-tools/trav.py, build.py) because
  toolkit static discovery stops at every JSR on MMC1 (TI-003). Roots: vectors, $FF00
  table, trampolines, far-call (Y,X) pairs from immediate ldx/ldy patterns resolved via
  $8059 tables, observed instructions, and 32 indirect-dispatch tables detected by the
  pattern `lda T,x|y / sta zp / lda T+1,x|y / sta zp+1 / jmp (zp)` (extent = until next
  accepted instruction/lowest target; all 32 tables end exactly at accepted code).
  Context rules: switched code keeps its own bank (only FarCall switches and it restores);
  fixed code reached statically has an unknown $8000 bank unless inherited from an
  observed/switched caller; stores to >= $8000 in fixed code drop the $8000 context.
  Rejection: paths reaching unofficial opcodes/BRK or overlapping decodes (unless
  observed) are removed with their fallthrough predecessors (6 instructions removed,
  bank 8 $9B2E/$9B95 area); 0 conflicts with observed code.
- Data: header, CHR (16 x 8 KiB Image), bank ids, vectors, jump tables, mode table
  $C0C0, 32 dispatch tables, internal title text, then a gap rule: gaps with no
  jsr/jmp/branch target into them and <10% bytes in terminated >=5-instruction official
  runs at any alignment are generic Data (the code-like spans themselves left unknown);
  uniform runs >=16 bytes are Data/Padding.
- All code regions were validated by map.annotate/map.validate decode views.

### Results
- 52,813 code bytes (35,479 Observed, 17,334 Static incl. 7 reset-stub copies of 75 B),
  74,510 data/text/padding bytes in PRG, 131,072 CHR image bytes, 16 header bytes.
- ROM classification: 98.57% (258411 / 262160 bytes classified; 3749 bytes unknown).
- Unknown residue: 80 ranges; largest are unreached code-like clusters in bank 13
  ($B937-$BC65), bank 5 $BB97, fixed bank $D6BA/$D86A/$DAD0/$E957 (leads L-001..L-004).

### Lead outcomes
- No prior leads (fresh workspace). New leads L-001..L-006 recorded in analysis/leads.json.

### Uncertainties
- Static-only code (17 KB) is structurally supported but reachability unproven.
- Generic data regions are a non-code decision, not a semantic claim; a short (<5
  instruction) unreached routine inside a data gap could be misclassified - revisit if
  any caller is found (L-005).
- The reset-stub copies are annotated as code with view $C001 / banks [-,-,2b,2b+1]
  (their own vectors target $C001); not reachable in observed mode 3.

## Round 1 - redirect r1 (attempt analysis/redirect/r1-a7, 2026-12-08)

Input: checkpoint pass-001 (98.57%, 3,749 unknown bytes in 80 ranges), commentary round 1.
Outputs: analysis/redirect/r1-a7/proposal.json (per-range dispositions, tiles the unknown
complement exactly: 3,749/3,749 bytes, no overlaps), ready leads L-007..L-014.

### Method
- Reference index over every accepted Code region (refs.py/q.py: absolute operands, branch
  targets, immediate pairs); per-gap disassembly, neighbours and consumers (gapinfo.py, nb.py).
- Static traversal (tr.py, reusing pass-001 trav.py) from pointer-established roots
  (SetupSequence1/SetupEnding slot stores, SceneFrameTable entries) with conflict check
  against non-code regions.
- checkcode.py: every proposed Code item decodes with official opcodes, ends exactly on its
  boundary with rts/jmp; scan: no jsr/jmp/branch (accepted or proposed code) targets a
  proposed Data item.
- Runtime (bounded, natural inputs, no RAM writes): e1 scenes 8/9, e2 scene 4, e3 camera cheat.

### Findings (code vs data, by structure)
- SceneFrameTable $D760: entries 8/9 ($D91B/$D93B) observed in full (Start time-out, then A/B
  during an at-bat); entry 4 $D86A observed after a natural third out; entry 15 $DAD0 is a
  single RTS; no code requests scene $0F. $DAD1-$DB28 unreferenced menu routine + metasprite
  $DB29.
- Bank 13 cluster: ten Seq1 handlers are NextPathPoint coroutines (jsr $BA1E pops the return
  address into SeqHandlerSlots so the next frame resumes after it); handlers 0-8 identical
  except the two lda # operands. Helpers $B937-$BC50, 4-byte position tables $B9A4/$B9D0
  (11 records each) and $BAB5/$BAE9 (13 records each), pose table $BB3A, metasprite $BC51.
  FormationStep9/Handler9 ($B86A/$B879) exist but EndingFormation calls steps 0-8 only.
  Trampolines $BEB8/$BEBF (0x1BEC8, phase-1 Data) are targets of this code.
- Bank 2 $BB97: metasprite (accepted code refs), unreferenced $BB9C DrawMetasprite routine,
  12-metasprite chain tiling $BC60-$BDB7.
- Fixed: NMI CHR-split variant $D6BA, MMC1 control/PRG writers $E331/$E391, scratch math
  $E957-$E9FE - complete routines, no callers.
- Small gaps: mostly rts-terminated routines without caller; tables split by consumer
  (e.g. $95B5 MoveStep table 8x4, $A4A3 mask table indexed by A mod 5, $8A86 16x5 records
  indexed by Random&$0F, $BCE8 indexed by and #1, $AF33 PPU string with len/addr header).
- 25 small gaps are interiors of accepted generic data runs (phase-1 heuristic exclusion only).
- Nine lone RTS bytes after terminal instructions: proposed Code at confidence 0.5 (weak).
- Correction: 119 B of far-call trampolines (ldx/ldy/jmp $FF09) are classified generic Data
  in five places (banks 0, 1, 9, 13); targets all resolve to accepted code.

### Reopened phase-1 rejection
- Phase 1 removed the bank-8 $9B2E/$9B95 paths (overlap rule). Decisive fact: beq at $9B99
  targets $9B2E, the high operand byte of jmp $9BC2. Revised inference: this is a localized
  branch anomaly inside the jsr-called routine $9B95 (caller $8B92 is accepted code); it does
  not affect $9B2F (sec/rts, target of beq at $9B03 in an Observed region). Proposed as code
  with the anomaly flagged (L-011).

### Remaining
- No unknown range is left without a disposition. Reachability remains static-only for the
  sequence-1 handlers (needs a home run), FormationStep9, scene $0F code and the library
  routines. Semantic labels are tentative where marked _Unref.

## Round 2 - disassembly pass-002 (2026-12-08)

Input: checkpoint pass-001 + redirect proposal analysis/redirect/r1-a7/proposal.json (L-007..L-014).
Output: checkpoint pass-002 (byte-identical), ROM classification 100.00% (0 unknown bytes).

### Independent review (analysis/pass-002/review.py -> review.txt, rts_idiom.py)
- Proposal tiles the unknown complement exactly (3,749/3,749 B, no overlap); 9 corrections
  overlap only generic Data regions (ids 1377/1378/1405 tail/1406-1409/1460/1490).
- Every Code item re-decoded with an independent table: official opcodes, exact end, terminal
  last instruction, every branch/jsr/jmp target an accepted or proposed instruction start; the
  only exception is the documented beq $9B99 -> $9B2E anomaly (L-011). No control flow from
  any code into proposed Data; whole-map rescan finds no other off-start target.
- Trampoline corrections (L-014 + 0x1BEC8/0x3F76): all 19 ldx/ldy pairs resolved through
  FarCall $E2E5 -> per-bank dispatcher $804C -> jump table $8059 to accepted instruction starts.
  Rescan of all Data/Padding for the trampoline byte shape finds no further instances.
- L-009 coroutine contract re-checked: NextPathPoint $BA1E pops the return address, stores
  +1 into $06B1/$06B2,x and returns to the caller's caller; SetupSequence1 $BC7E stores the
  handler addresses as lda #lo/#hi immediates.
- L-012: all 32 data items lie between accepted Data (or consumer-anchored code) with
  data-like content; no conflicting code evidence.
- L-013 (9 lone $60 bytes): accepted as Static code at confidence 0.6. Constraints combined:
  each byte directly follows a terminal instruction; all 9 are $60 (a data reading would need
  9 coincident values); no abs/indexed reader or pointer names them; accepted code already
  contains redundant consecutive RTS bytes ($9608-$960B bank 0, $A7A6-$A7A9 bank 9,
  $8EBF/$8EC0). Competing interpretation (unread one-byte data) has no consumer. Reachability
  unknown (probably none). Revisit if a reader/table base is found.
- Provenance: Observed only for actual fetches (e1/e2 natural; E-HR artificial); $D86A split
  per instruction; everything else Static with reachability stated separately.

### E-HR: artificial home run (analysis/pass-002/e_hr.py, e_hr_1.json)
- Patch $DC=1 per frame while the batted ball is in flight -> CheckBallLanding home-run branch
  ($DE=1, fielders $0F, music) -> PlayStillActive -> Call_SetupSequence1 -> FieldSequence 1.
- Fetched: Seq1 handler 0 (10/10), handler 9 (67/77), helpers $B937 (18/48), $B9FC (6/18),
  $BA31 (54/63), $BB1D (16/16), $BB3E (99/129), trampolines $BEB8/$BEBF (6/6), plus 806
  previously Static instruction starts elsewhere (banks 2/3/4/8/9/13/14/15). These regions were
  split into Observed (artificial) / Static runs. Not observed: handlers 1-8, FormationStep9/
  Handler9, scene $0F code, unreferenced library routines (Static).

### Remaining
- No unknown bytes. Open non-blocking items: natural home run never observed; L-005 semantic
  review of generic data; L-006 optional milestones; commentary for ~2.5 KB of new code and the
  editorial backlog (generic branch labels, numeric RAM).

## Round 2 - redirect r2 (attempt analysis/redirect/r2-b3, 2026-12-08)

- Input pass-002, 100% classified. Systematic audit of map vs all saved observed traces and static
  flow/data-read consistency (audit.py/audit.txt): only anomalies are $D780 in data and $9B99->$9B2E.
- $D780 (0x1D790): SceneFrameTable entry 0 target (RTS). Natural routes (demo exit, power-on) never
  fetch it (SceneId=0 only while NMI is off/about to be disabled; e1.json). Artificial SceneId=0
  patch fetches it (e2.json). -> L-015 ready (1 B Data->Code).
- $9B2E: latent original bug, boundary confirmed by observed jmp at $9B2C; caller guard on
  DeferredRequest=3 prevents the branch. -> L-018 rejected.
- Typed extents: HitPowerTable block 0x4C09-0x4CC8 exact (L-016); bank-5 batter sprite pointer
  tables (L-017, batgraph.py). MoveSpeedTable already exact.
- Static-only code reassessed: no reversion; L-013 lone RTS retained as weakest (reasons in handoff).
- Handoff: analysis/handoffs/round-2-redirect.md.

## Round 3 - disassembly pass-003 (2026-12-08)

Independent review of redirect r2-b3 ready leads; all checks are assertions in
analysis/pass-003/apply.py (asserts assume the pass-002 region ids; input backup analysis/pass-003/state.before.json).

- L-015 (0x1D790, $D780, fixed bank ctx [_,_,14,15]): bytes 0x1D770-0x1D78F are 16 words, entry 0 =
  $D780, entries 1-15 accepted code starts; RunSceneFrame loads the base by immediates and
  dispatches jmp (JumpVector). 0x1D790 = $60. Structural evidence: table entry-0 target + complete
  RTS handler; table extent closes at that target. Applied as Data 0x1D770+32 and Code 0x1D790+1,
  both Static 0.9. Reachability: artificial fetch only (r2-b3 e2.json, SceneId patch); natural
  unknown (e1.json routes did not fetch). Not claimed unused.
- L-016 (bank 1 / 8K bank 2): rechecked pointer words 0x4C39 = $8C39+16i (i=0..7), last row ends
  before Observed code 0x4CC9; RatingSpreadTable (0x5A94+128) values exactly {0..7}; HitPowerRow
  written only in ComputeHitLaunch (RandomRatingFactor result, 1, or |3). Applied 3 typed Data ranges.
- L-017 (bank 5 / 8K banks 10-11): batgraph.py closures re-asserted. Added independent selector
  domains for the two weaker tables: BatterLook (only writer LoadBatterLook, player-record byte $16)
  takes exactly 0..21 over all records -> 22 entries = B_L1; SpecialPlayerId (only writer
  LoadBatterLook, PlayerRecordPtrs index) has 70 ids because PlayerRecordPtrs (0x173D4) holds exactly
  70 words ending at its first target with contiguous 24-byte records -> 70 entries = C_L1.
  Residual assumption: lineup bytes are valid player ids (0..69). B_L2 split at 0x16010 (8K boundary).
- L-018: rejection retained (no new evidence).
- Unresolved (non-blocking): natural reachability of $D780; record layouts of batter metasprite
  data remain generic.

## Round 3 - redirect r3-c5 (2026-12-08)

Input pass-003 (100% classified). Static, read-only; scripts in analysis/redirect/r3-c5/.
- $AE62 (bank 5, 0x16E72+60): coherent code falling through onto $AE9E, branches to $AE9E and own
  starts, RAM operands, live-contract match (SpecialPlayerId/EveningSky) -> L-019 Data->Code
  (Static, reachability unknown). Commentary's "$AEA2" branch target is incorrect (all go to $AE9E).
- Whole-PRG data scan for integrated code (codescan*.py): 7 other candidates, all tables with
  consumers or repetitive byte patterns -> rejected (list in handoff).
- Bank 1 $BAD4: tail of DrawBattery pitcher sprite graph (PitcherId table $B20F, 70 entries; exact
  tiling $B29B-$BF48) -> L-020. Bank 0 $B24A head: tail of 1 KiB field-select nametable from $B003
  (CopyNametable1K) -> L-021.
- Handoff: analysis/handoffs/round-3-redirect.md.

## Round 4 - disassembly pass-004 (2026-12-08)
Independent review of the r3-c5 ready leads (tool analysis/pass-004/apply.py, asserts each check against ROM bytes).
- L-019 (0x16E72+60, bank 5 $AE62, ctx [10,11,14,15]): re-decoded with r1-a7/d65.py: 32 official instructions, last
  (lda #$00) falls through to Observed $AE9E (sta SpecialPlayerId); exits bne/beq/bne -> $AE9E; internal branches hit
  own starts. Compared with fixed-bank LoadRunnerFromVisitors ($E41A cmp #$0F / lda $05E4 / SpecialPlayerId): same
  contract. Own byte search for [lo in $62..$9D, $AE] in bank 5 and the fixed bank: only unrelated operands
  (sta $05AE, sta $03AE, ldx $6E85) -> no reader or caller. Applied Code Static 0.85; reachability unknown, not claimed dead.
  Competing interpretation (data table) has no consumer and conflicts with the exact fall-through integration.
- L-020: DrawBattery reader lda $B20F,y / lda $B210,y at file 0x68FB (y=$05AE*2) then lda ($07),y with y=$05B3*2 confirmed;
  pitchgraph.py re-run: 70 entries, 0 uncovered bytes $B29B-$BF48. Applied 0x721F+140 / 0x72AB+3246; remainder 0x6FB1+622.
- L-021: bank-0 code at $83A8 / $8432 loads Temp0=$B003 / $B403 then jsr $845E; $845E copies exactly 4 pages to $2007.
  Applied 0x3013+1024 / 0x3413+1024; remainders 0x2FDC+55 and 0x3813+1856 keep their generic evidence.
- Post-check: r2-b3 audit.py on pass-004 map clean (analysis/pass-004/audit.txt). No residual unknown bytes.
- Remaining (not classification questions): natural reachability of the L-019 fragment and *_Unref routines;
  layout of 0x3813+1856 (BattingView data) and 0x6FB1+622 (DrawBatteryData head) - semantic only.

## Round 4 - redirect r4-d9 (2026-12-08)

Input pass-004 (100% classified, commentary round 4 audit ok). Scripts/evidence in analysis/redirect/r4-d9/.
- Regression re-runs on pass-004 (audit.py, codescan x4, wordrefs + new wordmix.py): clean; 0 mixed code/data .word tables.
- E1 (artificial HR + SavedRunners:=1,1,1, e1_s1_111.json): PlaceSequenceRunners @Xge05 sets players 0-4 (5-7 random);
  Seq1Handler1-4,6 executed via SeqStepN / jmp (SeqHandlerSlots). Slot 8 ($04A0 = Runners+0) has no setter in the
  selector and is zeroed by SetupSequence1 -> handler 8 reachability open.
- Scene $0F: no Code writer of SceneInitRequest produces $0F (scene0f_writers.txt). Forced request runs InitScene_0F
  (no screen builder) and SceneFrame_0F (RTS) - mechanics only (e2_scene0f.json/png).
- E3 loss milestone (amazons_bot1 + $033F:=12,$B0:=3): score sign -> rules sign -> lineup -> game replays; 14 Static
  code regions fetched (artificial) (e3_loss.json).
- L-013 lone RTS: no jsr/jmp/word/word-1/immediate-pair references (lone_rts_refs.txt). Retained.
- Outcome: no ready lead; L-022 deferred-optional (provenance only). Recommendation: final acceptance.
  Handoff: analysis/handoffs/round-4-redirect.md.
