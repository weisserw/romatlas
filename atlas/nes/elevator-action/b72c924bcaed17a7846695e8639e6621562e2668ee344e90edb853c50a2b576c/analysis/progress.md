# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

- 2026-12-08 Round 1 started. Phase: disassembly (prompts/disassembly.txt), worker launched. Input checkpoint: none (fresh workspace).

## Round 1 disassembly pass (2026-12-08)

- Baseline: `run.py inspect` + `run.py baseline` (maps/baseline.json, generated/baseline, verified byte-identical).
- Static discovery (vectors, 26 task-table entries, 16-entry $F956 dispatch, 8 reviewed fragment roots) + runtime
  coverage from 12 traced scenarios (analysis/scenarios.json; traces/round1/cov_*.json) + inspected data gaps.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 bytes (Observed 13821, Static 5508), Data 13583, Image 8064.
- Per bank (classified/unknown): header 16/0; PRG0 8192/0 (code 3493, data 4699); PRG1 8192/0 (code 3629, data 4563);
  PRG2 8192/0 (code 6705, data 1487); PRG3 8192/0 (code 5502, data 2690); CHR 8192/0 (image 8064, data 128).
- Execution coverage (separate metric): 6348 ROM opcode addresses observed (13821 code bytes); RAM $0201-$022E observed.
- Verification: checkpoints round1-pass-001/002/003 byte-identical; final maps/round1-pass-003.json
  (analysis/round1-pass-003-verification.json). map.validate ok.
- Status: incomplete as a finished disassembly (generic data semantics, minimal labels, static-only code reachability and
  commentary remain); no unknown bytes. Handoff: analysis/handoffs/round1-disassembly.md. Leads: analysis/leads.json R1-L1..L6.
- Toolkit findings: 4 confirmed bugs + 2 missing features, none blocking — see analysis/toolkit-issues.md.
- Round 1 disassembly complete: checkpoint round1-pass-003; ROM classification 100.00% (40976/40976; 0 unknown); verification byte-identical; handoff analysis/handoffs/round1-disassembly.md; leads produced in analysis/leads.json. Percentage printed to user.
- Round 1 phase: commentary (prompts/commentary.txt) worker launched. Input checkpoint round1-pass-003.
- Round 1 commentary pass (2026-12-08): COMPLETE for current source. Prepared commentary/ (baseline round1-pass-003),
  annotated all 19329 code bytes + all data/image regions (headers for every task/routine, symbolic RAM/HW/constants,
  descriptive key branch labels, consumer-labelled data tables). review.json 533/533 reviewed, 739 units; editorial audit pending.
  Verification: commentary/verification.json byte_identical true; fresh checkpoint round1-commentary-001 (byte-identical,
  map unchanged). Reading copy commentary/reading-after.asm refreshed. Handoff analysis/handoffs/round1-commentary.md.
  Leads consumed R1-L2/L3/L4 (notes), produced R1-L7..L9. Classification unchanged 100.00% (40976/40976). No new toolkit issues.
- Round 1 commentary complete (gate met per worker): checkpoint round1-commentary-001; byte-identical; reading copy commentary/reading-after.asm; handoff analysis/handoffs/round1-commentary.md; leads R1-L7..L9 produced.
- Round 1 phase: redirect (prompts/redirect.txt) worker launched. Input checkpoint round1-commentary-001.
- Round 1 redirect pass (attempt r1-a1, 2026-12-08): input checkpoint round1-commentary-001; map/source/ROM unchanged
  (100.00%, 40976/40976, 0 unknown). Six traced scenarios (getaway-car clear, real game over, building cap/10, sent-back,
  2P deaths, natural traced boot): 1010 new ROM opcode addresses in 57 Static code regions, 0 contradictions.
  Exact extent proofs: metasprite block, sound block (41 sequences), $C487 building/door block, BuildingTileRows, 66 anim
  sequences. R1-L7 answered ($F0CC unreachable while player active). No ending exists (buildings loop).
  Leads: R1-L1..L9 updated/closed; ready R2-L1..R2-L7. New toolkit issue TI-007 (step unit alias). Handoff
  analysis/handoffs/round1-redirect.md; records analysis/redirect/r1-a1/. Recommendation: new disassembly/commentary cycle.
- Round 1 redirect complete: attempt analysis/redirect/r1-a1/; handoff analysis/handoffs/round1-redirect.md; ready leads R2-L1..R2-L7 produced (provenance upgrade, table extents, commentary semantic fixes); R1-L2/R1-L4 closed with rejection review; TI-007 added. Decision: new cycle warranted.
- Round 2 started. Phase: disassembly worker launched; consumes R2-L1..R2-L7. Input checkpoint round1-commentary-001.

## Round 2 disassembly pass (2026-12-08)

- Input: round1-commentary-001 (state restored from analysis/state.json; backup analysis/round2/state-before-round2.json). No re-baseline.
- R2-L1: 57 Static code regions split at observed runs; 1010 instructions / 2304 bytes Static->Observed (a6 natural; a1-a5 artificial, noted per region).
- R2-L2..R2-L6: 8 generic data blocks split into 153 exact sub-regions (metasprite tables, sound tables + 39 sequences + demo script,
  $C487 building/door sub-tables, building map tables, 66 animation sequences) + $D586 relabelled BulletAnimSeqs. Extent scripts re-run: identical output.
- Gameplay: g1 (patched start floor, artificial) + g2 (natural, unpatched) 1200 frames each of seeded ordinary input: 113 new opcodes (269 bytes Static->Observed).
  Gains dropped (77 -> 36) at ~8 min per run; gameplay stopped. g2 executed $F0CC (narrows R2-L7 claim; R3-L1).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 (Observed 16394, Static 2935), Data 13583, Image 8064. 741 regions, 190 labels.
- Per bank (bytes; 0 unknown everywhere): header data 16; PRG0 code 3493 (obs 2987) / data 4699; PRG1 code 3629 (obs 3381) / data 4563;
  PRG2 code 6705 (obs 5733) / data 1487; PRG3 code 5502 (obs 4293) / data 2690; CHR image 8064 / data 128.
- Verification: map.validate ok; checkpoint round2-pass-001 byte-identical (analysis/round2-pass-001-verification.json,
  map sha256 15260f8ee33d828593fedfb5218a144a89bf90d0c403e45ccb228c132c69c249).
- Status: incomplete as a finished disassembly (commentary must be re-prepared for the new region layout; table-indexed sub-tables open); no unknown bytes.
- Leads: R2-L1..R2-L6 verified, R2-L7 left ready for commentary, R3-L1 produced. Toolkit: no new issues (TI-001..TI-007 unchanged; analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round2-disassembly.md.
- Round 2 disassembly complete: checkpoint round2-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; handoff analysis/handoffs/round2-disassembly.md. Consumed R2-L1..L6 (verified); R2-L7 passed to commentary; produced R3-L1. Percentage printed to user.
- Round 2 phase: commentary worker launched. Input checkpoint round2-pass-001.

## Round 2 commentary pass (2026-12-08)
- Input round2-pass-001; round-1 commentary archived to analysis/round-1/commentary/; commentary re-prepared and annotations re-applied.
- All current source covered: 153 new data sub-regions named/annotated, 16 extra shared-tail animation sequences labelled,
  378 mechanical branch labels replaced, 232 pointer operands symbolised, stale block notes rewritten; R2-L7 consumed.
- review.json 741/741 reviewed (924 units; editorial audit pending). Verification byte-identical; checkpoint round2-commentary-001
  (analysis/round2-commentary-001-verification.json). Reading copy commentary/reading-after.asm refreshed.
- Leads: R3-L1 ready (runtime), R3-L2 produced (structure). Toolkit: no new issues.
- Handoff: analysis/handoffs/round2-commentary.md. Gate met.
- Round 2 commentary complete (gate met): checkpoint round2-commentary-001; byte-identical; reading copy commentary/reading-after.asm; handoff analysis/handoffs/round2-commentary.md; R2-L7 consumed; R3-L1 still ready; R3-L2 produced. Round-1 commentary preserved at analysis/round-1/commentary/.
- Round 2 phase: redirect worker launched. Input checkpoint round2-commentary-001.

## Round 2 redirect pass r2-a1 (2026-12-08)
- Input round2-commentary-001; map/source/ROM/binary unchanged (research records only). Classification 100.00% (40976/40976), 0 unknown.
- R3-L1 answered: g2 replay hit $F0CC once (frame 964), player flags $01 (dying) = enemy 8 floor 1 (analysis/redirect/r2-a1/r3l1_hits.json).
- R3-L2 re-verified (exact ranges r3l2_sequences.json; LampDarkPalettes 4x32 proven). Index-domain proofs for $E61D/$9CA1/$D187 (complete)
  and $F1E3 (except EnemyActionTable, read window overruns) -> R4-L1. FloorScrollY domain 0..30 (9 unread entries).
- Scenarios: demo abort (natural) + stairs up/down (artificial) executed 96 opcode starts in 12 Static regions -> R4-L2.
  Shaft fall (4 attempts) and 2P out-of-lives (3 attempts) not reached; deferred with trace-detail recipes.
- Leads: consumed R3-L1; updated R3-L2; produced R4-L1, R4-L2, R4-L3 (commentary corrections incl. 3 raw FloorVramTable operands).
- Handoff: analysis/handoffs/round2-redirect.md. Recommendation: new cycle (R3-L2, R4-L1, R4-L2, R4-L3). Toolkit: no new issues.
- Round 2 redirect (r2-a1) pass 1: handoff analysis/handoffs/round2-redirect.md; ready leads R3-L2, R4-L1, R4-L2, R4-L3; R3-L1 answered. Coordinator decision: handoff lists concrete next methods (shaft-fall trace $D9B9-$D9D9/CheckWalkAhead; 2P out-of-lives loop via walk-out-before-kill or scenario a5 route) -> continue redirect in same attempt before cycling.
- r2-a1 continuation (coordinator request): shaft-fall contract derived (CompareWithCarY far code: car >= 2 floors below, unlinked,
  floor != bottom; c1b-c1d had mis-indexed ShaftXRange) and fall reached (c1h, PlayerFallShaft $E174). 2P out-of-lives reached (c3d:
  walk out of intro car before kills; $BC12..GameOver). CompareWithCarY $98BB hi-byte defect noted. R4-L2 now 315 opcodes / 726 bytes
  in 32 Static regions (checkcov 0 non-starts); R4-L3 extended. Ready: R3-L2, R4-L1, R4-L2, R4-L3. Handoff updated.
- Round 2 redirect continuation complete: shaft fall (c1h) and 2P out-of-lives (c3d) reached; R4-L2 = 315 opcodes/726 bytes in 32 Static regions; R4-L3 extended (CompareWithCarY $98BB defect). Ready: R3-L2, R4-L1, R4-L2, R4-L3. Enemy shaft fall ($EE3D) deferred with recipe -> carry to round 3 redirect.
- Round 3 started. Phase: disassembly worker launched; consumes R3-L2, R4-L1, R4-L2 (R4-L3 to commentary). Input checkpoint round2-commentary-001.

## Round 3 disassembly pass (2026-12-08)
- Input round2-commentary-001 (map = round2-pass-001); state restored, existing classifications preserved, no re-baseline.
- R3-L2 verified (16 shared-tail sequences + LampDarkPalettes labelled); R4-L1 verified (exact sub-tables $E61D/$9CA1/$D187/$F1E3;
  EnemyActionTable end adjacency-only); R4-L2 verified (315 instr / 726 bytes Static->Observed in 32 regions; natural only $9E5A-$9E7D).
  R4-L3 passed to commentary. No gameplay (diminishing returns). Tools/results: analysis/round3/.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 (Observed 17120, Static 2209), Data 13583, Image 8064. 799 regions, 225 labelled.
- Per bank (bytes; 0 unknown everywhere): header data 16; PRG0 code 3493 (obs 3179) / data 4699; PRG1 code 3629 (obs 3469) / data 4563;
  PRG2 code 6705 (obs 5992) / data 1487; PRG3 code 5502 (obs 4480) / data 2690; CHR image 8064 / data 128.
- Verification: map.validate ok; checkpoint round3-pass-001 byte-identical (analysis/round3-pass-001-verification.json,
  map sha256 e525d5c386f75786f211c7890be6b87c4bf9cc83169cac4a95714793cd8bbfa3).
- Status: incomplete as a finished disassembly (commentary must adapt to the new layout; Static code and generic remainders open); no unknown bytes.
- Toolkit: no new issues found (TI-001..TI-007 unchanged; analysis/toolkit-issues.md). Handoff: analysis/handoffs/round3-disassembly.md.
- Round 3 disassembly complete: checkpoint round3-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; Code Observed 17120 / Static 2209; handoff analysis/handoffs/round3-disassembly.md; consumed R3-L2, R4-L1, R4-L2 (verified). Percentage printed to user.
- Round 3 phase: commentary worker launched (consumes R4-L3). Input checkpoint round3-pass-001.

## Round 3 commentary pass (2026-12-08)
- Round-2 commentary archived at analysis/round-2/commentary/ (identical copy); commentary re-prepared from round3-pass-001
  (799 regions) and annotations re-applied (tools/ann/70_round3.txt new).
- R4-L3 consumed (FloorVramTable operands incl. extra site $D113; FloorScrollY 9 unread; hop-table unread first bytes; EnemyActionTable
  window; $D270 note; CompareWithCarY @CarAboveFloor + slip; shaft-fall contract; StairTowardPlayer R3-L1 result).
  Backlog fixes: 7 missed immediate pointer pairs symbolised, bare addresses in prose replaced, JumpPhase2-4 headers.
- review.json 799/799 reviewed, 962 units, editorial_audit pending. Gate (current-source readability): MET.
- Verification: commentary verify byte_identical true (game.asm sha256 cc9d402a...d0b5); checkpoint round3-commentary-001
  byte-identical (analysis/round3-commentary-001-verification.json); reading copy commentary/reading-after.asm refreshed.
- Classification unchanged 100.00% (40976/40976). Toolkit: no new issues. Handoff: analysis/handoffs/round3-commentary.md.
- Round 3 commentary complete (gate met): checkpoint round3-commentary-001; byte-identical; reading copy commentary/reading-after.asm; handoff analysis/handoffs/round3-commentary.md; R4-L3 consumed; round-2 commentary preserved at analysis/round-2/commentary/.
- Round 3 phase: redirect worker launched (new attempt r3-a1). Input checkpoint round3-commentary-001.

## Round 3 redirect pass (attempt r3-a1, 2026-12-08)
- Input round3-commentary-001. Records only: map, source, ROM and binary are unchanged. Classification 100.00% (40976/40976).
- Targeted artificial AI scenarios (mon.py untraced monitor + traced replay): enemy jump action and Alt poses, enemy shaft fall,
  enemy and player roof crush, posed-enemy bullet hits, EnemyWait, enemy stairs exit. Negative: e6 (car onto player on its bottom floor).
- Leads produced: R5-L1 (828 B / 346 instr Static->Observed in 39 regions, 0 non-starts) and R5-L2 (commentary corrections).
- Residual Static after R5-L1: 1381 B. Generic data unchanged (no consumers found).
- Handoff: analysis/handoffs/round3-redirect.md. Attempt dir: analysis/redirect/r3-a1/. Toolkit: no new issues.
- Round 3 redirect (r3-a1) complete: handoff analysis/handoffs/round3-redirect.md; ready R5-L1 (Static->Observed 828 bytes/346 opcodes/39 regions, artificial) and R5-L2 (commentary fixes incl. anim-flag duck bit conflict). Deferred with reasons (reduced prospect/negative evidence): car-descend-onto-object $9C44, bullet-in-door $D4EC/$D385, rare branches; CHR routine blocked TI-004.
- Round 4 started. Phase: disassembly worker launched; consumes R5-L1. Input checkpoint round3-commentary-001.

## Round 4 disassembly pass (2026-12-08)
- Input round3-commentary-001 (map = round3-pass-001). analysis/state.json restored (799 regions). Classifications preserved, no re-baseline.
  Backups: analysis/round4/state-before-round4.json, analysis/round4/leads-before.json.
- R5-L1 verified: analysis/round4/r4_provenance.py read 17 traces/redirect-r3-a1/cov_*.json (5636 ROM opcode offsets, 0 non-starts;
  checkcov.py on maps/current.json: [] non-starts, 0 observed inside Static code). 39 Static code regions were split into observed and
  unobserved runs, and 346 instructions / 828 bytes went Static->Observed. All are artificial (RAM-patched), and the evidence says so
  for each region. Regions 799 -> 839; labels 225 unchanged. Result: analysis/round4/r4_provenance_result.json.
- R5-L2 left for commentary. No gameplay driven (no substantial gains evident; remaining Static code needs specific state contracts).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 (Observed 17948, Static 1381), Data 13583, Image 8064.
- Per bank (classified/unknown): header 16/0; PRG0 8192/0 (code 3493: obs 3232, static 261; data 4699); PRG1 8192/0 (code 3629: obs 3469,
  static 160; data 4563); PRG2 8192/0 (code 6705: obs 6096, static 609; data 1487); PRG3 8192/0 (code 5502: obs 5151, static 351;
  data 2690); CHR 8192/0 (image 8064, data 128).
- Verification: map.validate ok. Checkpoint round4-pass-001 is byte-identical (analysis/round4-pass-001-verification.json,
  map sha256 2f2a8aa3fd906f5f031376183d680077cb774c8bae3fa71af16dd60a1895629b).
- Status: incomplete as a finished disassembly. Commentary must adapt to the new provenance splits and R5-L2, and 1381 B of Static code
  plus generic remainders are open. There are no unknown bytes.
- Toolkit: no new issues found (TI-001..TI-007 unchanged; analysis/toolkit-issues.md). Handoff: analysis/handoffs/round4-disassembly.md.
- Round 4 disassembly complete: checkpoint round4-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; Code Observed 17948 / Static 1381; R5-L1 verified, R5-L2 left ready for commentary. Percentage printed to user.
- Round 4 disassembly complete: checkpoint round4-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; Observed 17948 / Static 1381; R5-L1 verified; 40 provenance splits (799->839 regions), no label changes. Handoff analysis/handoffs/round4-disassembly.md. Percentage printed to user.
- Round 4 phase: commentary worker launched (consumes R5-L2). Input checkpoint round4-pass-001.

## Round 4 commentary (2026-12-08)
- Input round4-pass-001.  The round-3 commentary was preserved at analysis/round-3/commentary/, then commentary/ was
  re-prepared (839 regions) and the annotations re-applied.  R5-L2 consumed: the ObjAnimFlags bit1 "jump" was
  resolved to a prone pose from hit-box, bullet and metasprite evidence, and duck/prone, bullet-height, crush and
  enemy-state names were corrected.  Artificial-only provenance wording was added.
- review.json 839/839 reviewed (159 round 4), 997 units; audit pending.  Verify byte_identical true (game.asm 73bff3f2...1540).
- Round 4 commentary complete (gate met): checkpoint round4-commentary-001; byte-identical; reading copy
  commentary/reading-after.asm; handoff analysis/handoffs/round4-commentary.md.  No new toolkit issues.
- Round 4 commentary complete (gate met): checkpoint round4-commentary-001; byte-identical; reading copy refreshed; handoff analysis/handoffs/round4-commentary.md; R5-L2 consumed (bit0 duck / bit1 prone resolved from code; misleading names corrected). Round-3 commentary preserved at analysis/round-3/commentary/; identical duplicate scratch/commentary-round3-premove removed by coordinator after diff.
- Round 4 phase: redirect worker launched (attempt r4-a1). Input checkpoint round4-commentary-001.

## Round 4 redirect (r4-a1, 2026-12-08)
- Input round4-commentary-001 (map round4-pass-001). Research records only; map/source/ROM/binary unchanged.
- Corrected premises: the r3-a1 e6 deaths were bullet kills (pit is standable), and r2-a1 c3d zeroed lives before every
  kill. Artificial invulnerability (hit flag cleared) plus untraced waits with windowed tracing reached CheckPitCrush
  crush/edge, left-door entry plus in-door bullet window, the 2P life-switch/alone loops, restart beside a pending door,
  the SentBackUp tail, SndCmdSetSweep (gameplay music) and CheckWalkAhead's car branch.
- Ready: R6-L1 (411 B / 187 instr Static->Observed in 27 regions, artificial; Static 1381 -> 970) and R6-L2 (commentary).
  Attempt analysis/redirect/r4-a1/; handoff analysis/handoffs/round4-redirect.md. Scratch cleaned (uncited old logs).
  No new toolkit issues.
- Round 4 redirect (r4-a1) complete: handoff analysis/handoffs/round4-redirect.md; corrected premises for CheckPitCrush and 2P lives branches; ready R6-L1 (411 B / 187 opcodes / 27 regions Static->Observed, artificial) and R6-L2 (commentary corrections). Deferred w/ reasons: enemy pit-crush jumps, $D385, $F7B0, small branch stubs (provenance-only, rising cost).
- Round 5 started. Phase: disassembly worker launched; consumes R6-L1. Input checkpoint round4-commentary-001.

## Round 5 disassembly pass (2026-12-08)
- Input round4-commentary-001 (map = round4-pass-001). analysis/state.json restored (839 regions). Classifications preserved, no re-baseline.
  Backups: analysis/round5/state-before-round5.json, analysis/round5/leads-before.json.
- R6-L1 verified: analysis/round5/r5_provenance.py read 22 traces/redirect-r4-a1/cov_*.json (5494 ROM opcode offsets, 0 non-starts;
  checkcov.py on maps/current.json: [] non-starts, 0 observed inside Static code). 27 Static code regions split (20 whole), 187
  instructions / 411 bytes Static->Observed, all artificial (RAM-patched), stated per region. Regions 839 -> 849; labels 225 unchanged.
  Result: analysis/round5/r5_provenance_result.json.
- R6-L2 left for commentary. No gameplay driven (no substantial gains evident).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 (Observed 18359, Static 970), Data 13583, Image 8064.
- Per bank (classified/unknown): header 16/0; PRG0 8192/0 (code 3493: obs 3357, static 136; data 4699); PRG1 8192/0 (code 3629: obs 3580,
  static 49; data 4563); PRG2 8192/0 (code 6705: obs 6239, static 466; data 1487); PRG3 8192/0 (code 5502: obs 5183, static 319;
  data 2690); CHR 8192/0 (image 8064, data 128).
- Verification: map.validate ok. Checkpoint round5-pass-001 byte-identical (analysis/round5-pass-001-verification.json,
  map sha256 a9a118abdb9ba220d00ee56e5bd63499faa2ff732eeef167f512e0c3d52d6401).
- Status: incomplete as a finished disassembly (970 B Static code, generic remainders, commentary must adapt to 10 new splits and R6-L2).
  No unknown bytes. Toolkit: no new issues found (analysis/toolkit-issues.md). Handoff: analysis/handoffs/round5-disassembly.md.
- Round 5 disassembly complete: checkpoint round5-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; Observed 18359 / Static 970; R6-L1 verified, R6-L2 left ready. Percentage printed to user.
- Round 5 disassembly complete: checkpoint round5-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; Observed 18359 / Static 970; R6-L1 verified; 10 new provenance splits, no label changes. Handoff analysis/handoffs/round5-disassembly.md. Percentage printed to user.
- Round 5 phase: commentary worker launched (consumes R6-L2). Input checkpoint round5-pass-001.
- Round 5 commentary complete (gate met): checkpoint round5-commentary-001 (map = round5-pass-001); fresh commentary verify byte-identical
  (game.asm a4e00bc1...07e4aa); reading copy refreshed. Round-4 commentary archived at analysis/round-4/commentary/ (diff -r identical; scratch copy
  removed). Re-prepared from round5-pass-001 (849 regions); R6-L2 consumed (CheckPitCrush/e6 correction, crush mark ElevFlags bit5, door scan, in-door
  bullet window, sweep command, 2P loops, restart beside door, sent-back tail). review.json 849/849 reviewed, 1007 units; editorial_audit pending.
  Handoff analysis/handoffs/round5-commentary.md.
- Round 5 commentary complete (gate met): checkpoint round5-commentary-001; byte-identical; reading copy refreshed; handoff analysis/handoffs/round5-commentary.md; R6-L2 consumed; round-4 commentary preserved at analysis/round-4/commentary/.
- Round 5 phase: redirect worker launched (attempt r5-a1). Input checkpoint round5-commentary-001.
- Round 5 redirect (attempt r5-a1) complete: input round5-commentary-001; research/leads only (map/source unchanged). New ready leads R7-L1 (exact
  pointer-chain structure of $F394-$F4BE: EnemyDoorXTable 32 words -> 10x16 spawn-X records $F3D4-$F473; DoorXByFloor 32 words -> 5 $FF lists
  $F4B4-$F4BE; FillF4BD first 2 bytes are consumed list bytes, remaining fill $F4BF-$F4DA) and R7-L2 (commentary). EnemyActionTable end re-reviewed
  (80 vs 81 equally consistent; no index bound). Rejection review for all other residuals in analysis/handoffs/round5-redirect.md. ROM classification
  100.00% (40976/40976; 0 unknown); Observed 18359 / Static 970.
- Round 5 redirect (r5-a1) complete: handoff analysis/handoffs/round5-redirect.md (includes rejection review for all other residuals). Ready R7-L1 ($F394-$F4BE = two per-floor pointer tables + records/lists; real $FF fill $F4BF-$F4DA) and R7-L2 (commentary).
- Round 6 started. Phase: disassembly worker launched; consumes R7-L1. Input checkpoint round5-commentary-001.

## Round 6 disassembly pass (2026-12-09)
- Input round5-commentary-001 (map = round5-pass-001). analysis/state.json restored (849 regions); classifications preserved, no re-baseline.
  Backups: analysis/round6/state-before-round6.json, analysis/round6/leads-before.json, analysis/round6/regions-before.json.
- R7-L1 verified and applied (static; analysis/round6/r6_apply.py): generic Data $F394 (297, id 2810) and $FF run $F4BD (30, id 2092)
  replaced by EnemyDoorXTable $F394/64, EnemySpawnXRecords $F3D4/160, DoorXByFloor $F474/64, DoorXLists $F4B4/11, generic $FF run
  $F4BF/28 (all Data, Static). Regions 849 -> 852. No byte-count change. R7-L2 left ready (commentary).
- Bounded code-operand scan over all generic blocks (analysis/round6/codescan.out): no new consumers. No gameplay driven (static lead only).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
- Kinds: Code 19329 (Observed 18359, Static 970), Data 13583, Image 8064. Per bank (classified/unknown): header 16/0; PRG0 8192/0;
  PRG1 8192/0; PRG2 8192/0; PRG3 8192/0; CHR 8192/0 (per-kind split unchanged from round 5).
- Verification: map.validate ok; checkpoint round6-pass-001 byte-identical (analysis/round6-pass-001-verification.json, map sha256
  7ffe375db04250a0048d4c73caa21695a3def2dce4e45c629b107de077be8016).
- Status: incomplete as finished disassembly (970 B Static code; generic remainders documented). Toolkit: no new issues found
  (analysis/toolkit-issues.md). Handoff: analysis/handoffs/round6-disassembly.md.
- Round 6 disassembly complete: checkpoint round6-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; R7-L1 verified/applied (5 regions replace 2), R7-L2 left ready. Handoff analysis/handoffs/round6-disassembly.md.
- Round 6 disassembly complete: checkpoint round6-pass-001; ROM classification 100.00% (40976/40976; 0 unknown); byte-identical; R7-L1 verified/applied (5 exact regions $F394-$F4DA); codescan of other generic blocks found nothing new. Handoff analysis/handoffs/round6-disassembly.md. Percentage printed to user.
- Round 6 phase: commentary worker launched (consumes R7-L2). Input checkpoint round6-pass-001.
- Round 6 commentary complete (gate met): checkpoint round6-commentary-001 (map = round6-pass-001); fresh commentary verify byte-identical
  (game.asm 3c10c084...72ade8); reading copy refreshed. Round-5 commentary archived at analysis/round-5/commentary/ (diff -r identical; scratch copy
  removed). Re-prepared from round6-pass-001 (852 regions). R7-L2 consumed: EnemyDoorXTable->EnemySpawnXPtrs, new notes for EnemySpawnXRecords /
  DoorXByFloor / DoorXLists / Data_F4BF, FillF4BD dropped, SpawnEnemy doc-door rule corrected (X is skipped, not used), EnemyActionTable 80/81 note.
  review.json 852/852 reviewed, 1009 units; editorial_audit pending. Handoff analysis/handoffs/round6-commentary.md.
- Round 6 commentary complete (gate met): checkpoint round6-commentary-001; byte-identical; reading copy refreshed; handoff analysis/handoffs/round6-commentary.md; R7-L2 consumed; round-5 commentary preserved at analysis/round-5/commentary/.
- Round 6 phase: redirect worker launched (attempt r6-a1). Input checkpoint round6-commentary-001.
- Round 6 redirect (attempt r6-a1) complete: input round6-commentary-001; research/leads only (map/source/state unchanged; no runtime). Systematic
  pointer-table audit of ALL Data regions (R7-L1 lesson): no missed structure, no target into generic blocks, no pool over-read. Editorial findings:
  MetaspriteOffsetLists unused-index lists, Data_973A consistent with slot-24 tail of MetaspriteAttrLists (16-byte pitch ends at DrawTileString),
  Data_A281 words = ChrPayloadCopy/DrawTileString entries, spawn Xs $20/$68/$90 = document-door Xs (real doors absent from SnapToDoorX list; $D8
  open), 90 map-vs-commentary label mismatches (incl. $F2B6 conflict). New leads R8-L1/R8-L2 (editorial only). Round-5 rejection review re-checked
  and reused. Terminal recommendation: proceed to final editorial audit. ROM classification 100.00% (40976/40976; 0 unknown); Observed 18359 / Static 970.
  Handoff analysis/handoffs/round6-redirect.md.
- Round 6 redirect (r6-a1) complete: handoff analysis/handoffs/round6-redirect.md. Systematic pointer-table decode over all data regions found no missed structure. Rejection review (round 5 reused, each premise re-checked) inspected by coordinator: residuals = provenance-only Static code 970 B/143 regions, EnemyActionTable end 80/81 (data either way), 9 generic blocks with no consumer, CHR routine blocked by TI-004, no ending exists. Coordinator accepts: no further structure research cycle. Ready editorial leads R8-L1, R8-L2.
- Final phase: final editorial acceptance (commentary prompt, final-acceptance mode) worker launched; consumes R8-L1, R8-L2; performs editorial audit. Input checkpoint round6-commentary-001.

## Final editorial acceptance (2026-12-09)
- Input: round6-commentary-001.  R8-L2: 81 map labels were set to the reviewed source names through RPC map.annotate
  (label only; analysis/final/relabel.py; backup analysis/final/state-before-final.json).  $F2B6 =
  EnemyDuckShootAnimRight, taken from the EnemyPose consumer.  store/map validate ok.  New checkpoint **final-001** is
  byte-identical (analysis/final-001-verification.json, map sha256 41bc5424...e27e).
- Round-6 commentary preserved at analysis/round-6/commentary/ (diff -r identical).  Commentary re-prepared from
  final-001 (852 regions); source, tools, review, uncertainties and progress carried over.
- R8-L1 notes added.  Sweep fixes: $EC62->$EC67 in an execution claim, plus OverlaySelect, JoyNHeld/JoyNEdgeA and
  CarStripTables.  The instruction-level diff to round 6 is empty.
- editorial_audit is reviewed (commentary/editorial-audit.md).  `commentary.py audit` ok: byte_identical, 852 regions,
  1009 units, editorial_audit=true (commentary/audit.json).  reading-after.asm refreshed.
- ROM classification is 100.00% (40976/40976; 0 unknown).  Code 19329 (Observed 18359 / Static 970), Data 13583,
  Image 8064.
- Completion: whole-ROM classification is complete under the workflow.md contract, and the final editorial audit
  passed.  Residual caveats are documented (Static-only provenance, EnemyActionTable 80/81, 9 generic blocks, CHR RAM
  routine / TI-004, no ending).  Terminal handoff: analysis/handoffs/final-acceptance.md.
- Final editorial acceptance complete: checkpoint final-001 (81 map labels reconciled, map otherwise = round6-pass-001); commentary.py audit ok (852/852 regions, 1009 units, editorial_audit reviewed); byte-identical; handoff analysis/handoffs/final-acceptance.md; commentary/editorial-audit.md. Round-6 commentary preserved at analysis/round-6/commentary/.
- Coordinator: archive-options.json written after inspecting /root/romatlas/scripts/archive.py document contract. documents = final-acceptance handoff, all round 1-6 phase handoffs, analysis/redirect/r2-a1/static_findings.md. omitted_documents = analysis/round-N/commentary/*.md snapshots (progress/uncertainties superseded by cumulative current commentary files; AGENTS/prompt/workflow are generated instruction copies). No archive executed, no cleanup.
- ORCHESTRATION TERMINAL HANDOFF (2026-12-09): workflow reached documented terminal handoff. ROM classification 100.00% (40976/40976; 0 unknown); final checkpoint final-001; editorial audit passed; byte-identical. Residuals (classified, not unknown): 970 B static-only code/143 regions (execution coverage 94.98%), EnemyActionTable end 80/81, 9 generic data blocks, CHR-resident RAM routine stored as data (TI-004), no ending exists. Toolkit issues TI-001..TI-007 in analysis/toolkit-issues.md.
