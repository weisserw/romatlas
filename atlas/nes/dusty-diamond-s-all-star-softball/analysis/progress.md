# Disassembly progress

## Coordinator state (goal.md orchestration)

- Round: 4
- Current phase: TERMINAL HANDOFF reached (2026-12-08); see analysis/handoffs/final.md. No archive/cleanup performed.
- Final checkpoint: pass-004 (verified byte-identical); archive selection in archive-options.json
- Phase history:
  - R1 disassembly: done, checkpoint pass-001 verified; ROM classification: 98.57% (258411 / 262160 bytes classified; 3749 bytes unknown). Leads produced L-001..L-006. Handoff analysis/handoffs/round-1-disassembly.md
  - R1 commentary: complete; all classified source named/commented, commentary/verification.json byte-identical, reading copy commentary/reading-after.asm. Editorial backlog for final acceptance: 565 generic @skip branch labels, ~490 numeric RAM addresses. Handoff analysis/handoffs/round-1-commentary.md
  - R1 redirect: done (attempt analysis/redirect/r1-a7); ready leads L-007..L-014 proposing classification of all 3,749 unknown bytes (2,469 code / 1,280 data) + 119 B data->code corrections. Handoff analysis/handoffs/round-1-redirect.md
  - R2 disassembly: done, checkpoint pass-002 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-007..L-014 verified+applied; artificial home-run scenario observed bank-13 sequence. Handoff analysis/handoffs/round-2-disassembly.md
  - R2 commentary: complete; round-1 commentary preserved at analysis/round-1/commentary/; review.json 1,700/1,700; commentary/verification.json + commentary/audit.json ok/byte-identical; @skip 565->13, numeric RAM operands ->0. Raised: $D780 classified data but executes as scene-0 RTS; $9B99 mid-instruction branch. Handoff analysis/handoffs/round-2-commentary.md
  - R2 redirect: done (attempt analysis/redirect/r2-b3); whole-map trace cross-check clean except L-015 ($D780 data->code RTS, ready/high); L-016/L-017 data-type refinements (ready/low); L-018 ($9B99 mid-instruction branch) rejected as original unreachable quirk; no reversions recommended. Handoff analysis/handoffs/round-2-redirect.md
  - R3 disassembly: done, checkpoint pass-003 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-015 (0x1D790 data->code RTS), L-016, L-017 applied; L-018 stays rejected. Handoff analysis/handoffs/round-3-disassembly.md
  - R3 commentary: complete; round-2 commentary preserved at analysis/round-2/commentary/; commentary/audit.json ok, editorial_audit=true, byte-identical, 1,709 regions; 0 plain @skip. Raised: bank 5 $AE62 (0x16E72, 60 B data) decodes as coherent code (likely dead). Handoff analysis/handoffs/round-3-commentary.md
  - R3 redirect: done (attempt analysis/redirect/r3-c5); L-019 bank-5 $AE62 0x16E72+60 data->code (ready/high); L-020 bank-1 $BAD4 and L-021 bank-0 $B24A data role relabels (ready/low); hidden-code sweep of all PRG data: 7 other candidates rejected. Handoff analysis/handoffs/round-3-redirect.md
  - R4 disassembly: done, checkpoint pass-004 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-019 (0x16E72+60 data->code), L-020, L-021 applied. Handoff analysis/handoffs/round-4-disassembly.md
  - R4 commentary: complete; round-3 commentary preserved at analysis/round-3/commentary/; commentary/audit.json ok, byte-identical, 1,710/1,710 regions; no new structural questions. Handoff analysis/handoffs/round-4-commentary.md
  - R4 redirect: done (attempt analysis/redirect/r4-d9); 0 bytes proposed, no ready leads; regression re-run clean; Seq1 handlers 1-4,6 and loss path observed (artificial). Coordinator inspected rejection review: sound. Handoff analysis/handoffs/round-4-redirect.md
  - Final acceptance (coordinator): map/store validate ok; commentary verify + audit ok/byte-identical (1,710/1,710, editorial_audit true). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Handoff analysis/handoffs/final.md

Workers append their detailed pass records below the coordinator section and
leave a compact handoff at analysis/handoffs/round-<N>-<phase>.md.

## Pass records

### Pass pass-001 (round 1, disassembly, 2026-12-08) - ended normally, incomplete

ROM classification: 98.57% (258411 / 262160 bytes classified; 3749 bytes unknown).

- Game: Dusty Diamond's All-Star Softball (NA). MMC1, PRG mode 3 ($C000-$FFFF fixed =
  PRG banks 14/15), FarCall $E2E5 is the only PRG switch (restores caller bank).
- Baseline: `python3 run.py baseline` created maps/baseline.json, generated/baseline,
  analysis/baseline-verification.json (byte_identical true).
- Checkpoint: `pass-001` -> maps/pass-001.json (sha256 a5fb34d0...4811),
  generated/pass-001, analysis/pass-001-verification.json: ok=true, byte_identical=true.
  map.validate ok; analysis/state.json saved; maps/current.json exported.
- Composition (internal map): Code 52,813 B (Observed 35,479; Static 17,334), Data
  68,880 B (incl. header 16), Padding 5,630 B, Text 16 B, Image (CHR) 131,072 B,
  Unknown 3,749 B; 1,513 regions.

| Range | File offsets | Code | Data/Text/Padding | Image | Unknown |
|---|---|---|---|---|---|
| Header | 0x00000-0x0000F | 0 | 16 | 0 | 0 |
| PRG bank 0 | 0x00010-0x0200F | 7336 | 802 | 0 | 54 |
| PRG bank 1 | 0x02010-0x0400F | 3643 | 4393 | 0 | 156 |
| PRG bank 2 | 0x04010-0x0600F | 6859 | 1108 | 0 | 225 |
| PRG bank 3 | 0x06010-0x0800F | 1762 | 6410 | 0 | 20 |
| PRG bank 4 | 0x08010-0x0A00F | 2518 | 5621 | 0 | 53 |
| PRG bank 5 | 0x0A010-0x0C00F | 569 | 7028 | 0 | 595 |
| PRG bank 6 | 0x0C010-0x0E00F | 1474 | 6643 | 0 | 75 |
| PRG bank 7 | 0x0E010-0x1000F | 68 | 8107 | 0 | 17 |
| PRG bank 8 | 0x10010-0x1200F | 7316 | 631 | 0 | 245 |
| PRG bank 9 | 0x12010-0x1400F | 3252 | 4838 | 0 | 102 |
| PRG bank 10 | 0x14010-0x1600F | 1260 | 6863 | 0 | 69 |
| PRG bank 11 | 0x16010-0x1800F | 1306 | 6785 | 0 | 101 |
| PRG bank 12 | 0x18010-0x1A00F | 2129 | 5940 | 0 | 123 |
| PRG bank 13 | 0x1A010-0x1C00F | 3137 | 3720 | 0 | 1335 |
| PRG bank 14 | 0x1C010-0x1E00F | 7352 | 493 | 0 | 347 |
| PRG bank 15 | 0x1E010-0x2000F | 2832 | 5128 | 0 | 232 |
| CHR (16x8K) | 0x20010-0x4000F | 0 | 0 | 131072 | 0 |

- Execution coverage (separate metric): 16,736 distinct observed instruction starts
  across S1-S5 (session 2); observed-provenance code 35,479 bytes.
- Scenarios (analysis/scenarios.json): boot/title/menus; 1P fast pitch field select,
  rules signs and draft; game 1 batting/running and pitching/fielding; mercy-rule win
  (RAM patch $032F=12, $00B0=3) -> score/password sign -> game 2 lineup; all five 1P
  parks; password route to the Amazons final (sourced password confirmed); lineup
  edits; Amazons win (patched) -> V-formation ending; hidden credits screen; 2P slow
  pitch with PROFESSIONAL park option and 2P game. Deferred: loss path, wrong password,
  Amazons-team password, camera cheat, tournament games 3-5 re-trace.
- Method/evidence: analysis/investigation.md; tools analysis/pass-001-tools/; durable
  evidence traces/pass-001/ (obs_*.json.gz trace aggregates, code.json.gz traversal
  result, regions.json.gz annotation batch, unknown_gaps.json, snapshots/, frames/).
- Session note: the first emulator session (~22.5K observed instructions) was lost when
  the local socket bridge crashed after a client was killed mid-request; scenarios were
  re-run in a second session with a threaded bridge and periodic aggregate dumps. Only
  second-session evidence is used.
- Leads: none pre-existing; new L-001..L-006 (analysis/leads.json).
- Toolkit issues (analysis/toolkit-issues.md): TI-001 confirmed bug (NES emulator.input
  ignores documented button/pressed), TI-002 confirmed bug (discover `budget` ignored;
  `max_instructions` used), TI-003 missing feature (MMC1 static discovery stops at every
  JSR/indexed store), TI-004 suspected performance issue (tracing ~10x slower, ~0.1 fps
  on credits screen). None blocking.
- Status: incomplete (3,749 bytes unknown). Handoff: analysis/handoffs/round-1-disassembly.md.

### Commentary round 1 (2026-12-08) - complete

- Prepared commentary/ from pass-001 (commentary.py prepare; baseline byte-identical).
- Readability complete for all classified source: 1,141 code labels named (989 hand-commented
  headers, 150 generated trampoline/API/stub descriptions), 217 RAM symbols, constants,
  pointer expressions, unknown-range notes; review.json 1,593/1,593 entries reviewed
  (editorial audit pending). Source generated reproducibly by commentary/tools/build.py.
- Verification: commentary/verification.json ok=true, byte_identical=true; reading copy
  commentary/reading-after.asm refreshed.
- Redirect questions: SceneFrameTable $D760 -> unknown scene handlers; bank-6 sequence
  handler pointers into unknown ranges; bank-5 $B3C2 and bank-4 $95B5/$BCE8 read as data;
  fixed $E331/$E391 routines. Details: commentary/uncertainties.md,
  analysis/handoffs/round-1-commentary.md. Classification unchanged (98.57%).
- No toolkit issues found in this phase.


### Redirect round 1 (attempt analysis/redirect/r1-a7, 2026-12-08) - ended normally, not interrupted

- Input checkpoint pass-001 (98.57%, 3,749 unknown B / 80 ranges); map/state/source unchanged.
- Ready leads L-007..L-014 (analysis/leads.json); per-range proposal
  analysis/redirect/r1-a7/proposal.json covers all 3,749 unknown bytes (2,469 code incl.
  64+41-start observed, 1,280 data) plus 119 B data->code trampoline corrections.
  Superseded L-001..L-004; L-005/L-006 updated.
- Runtime (natural inputs, no RAM writes): scenes 8/9 handlers observed (e1), scene 4 handler
  observed after a natural third out (e2), camera cheat flag set (e3). Server stopped.
- Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
- Recommendation: run disassembly round 2 to review/apply L-007..L-014.
- Handoff: analysis/handoffs/round-1-redirect.md.

### Pass pass-002 (round 2, disassembly, 2026-12-08) - ended normally; classification complete, ROM work incomplete (commentary/editorial pending)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: state restored from analysis/state.json (pass-001); redirect proposal
  analysis/redirect/r1-a7/proposal.json. Baseline not recreated.
- Checkpoint: `pass-002` -> maps/pass-002.json (sha256 1ea23a14...aaf5, = maps/current.json),
  generated/pass-002, analysis/pass-002-verification.json: ok=true, byte_identical=true.
  map.validate ok; analysis/state.json saved; maps/current.json exported. Server stopped.
- Composition: Code 55,401 B (Observed 37,378; Static 18,023), Data 70,041 B (incl. header),
  Padding 5,630, Text 16, Image (CHR) 131,072, Unknown 0; 1,700 regions.

| Range | File offsets | Code (Obs/Static) | Data/Text/Padding | Image | Unknown |
|---|---|---|---|---|---|
| Header | 0x00000-0x0000F | 0 (0/0) | 16 | 0 | 0 |
| PRG bank 0 | 0x00010-0x0200F | 7350 (3881/3469) | 842 | 0 | 0 |
| PRG bank 1 | 0x02010-0x0400F | 3724 (1861/1863) | 4468 | 0 | 0 |
| PRG bank 2 | 0x04010-0x0600F | 6992 (4631/2361) | 1200 | 0 | 0 |
| PRG bank 3 | 0x06010-0x0800F | 1825 (941/884) | 6367 | 0 | 0 |
| PRG bank 4 | 0x08010-0x0A00F | 2542 (2173/369) | 5650 | 0 | 0 |
| PRG bank 5 | 0x0A010-0x0C00F | 766 (534/232) | 7426 | 0 | 0 |
| PRG bank 6 | 0x0C010-0x0E00F | 1474 (1024/450) | 6718 | 0 | 0 |
| PRG bank 7 | 0x0E010-0x1000F | 68 (68/0) | 8124 | 0 | 0 |
| PRG bank 8 | 0x10010-0x1200F | 7504 (5095/2409) | 688 | 0 | 0 |
| PRG bank 9 | 0x12010-0x1400F | 3373 (2194/1179) | 4819 | 0 | 0 |
| PRG bank 10 | 0x14010-0x1600F | 1260 (907/353) | 6932 | 0 | 0 |
| PRG bank 11 | 0x16010-0x1800F | 1394 (1204/190) | 6798 | 0 | 0 |
| PRG bank 12 | 0x18010-0x1A00F | 2146 (1566/580) | 6046 | 0 | 0 |
| PRG bank 13 | 0x1A010-0x1C00F | 4225 (3215/1010) | 3967 | 0 | 0 |
| PRG bank 14 | 0x1C010-0x1E00F | 7694 (5728/1966) | 498 | 0 | 0 |
| PRG bank 15 | 0x1E010-0x2000F | 3064 (2356/708) | 5128 | 0 | 0 |
| CHR (16x8K) | 0x20010-0x4000F | 0 (0/0) | 0 | 131072 | 0 |

- Lead outcomes (independent review: analysis/pass-002/review.py/review.txt, rts_idiom.py):
  L-007 verified (265 code + 5 data; $D91B/$D93B Observed natural, $D86A split Observed/Static);
  L-008 verified (309 Static code); L-009 verified (1,060 code + 201 data + 14 B correction);
  L-010 verified (196 code + 349 data); L-011 verified (630 code + 108 data + 7 B correction,
  reopened $9B2F/$9B95 accepted, beq->$9B2E anomaly emitted byte-identically);
  L-012 verified (617 data); L-013 verified at confidence 0.6 (9 trailing RTS bytes, see
  investigation.md); L-014 verified (98 B Data->Code trampolines). Apply script
  analysis/pass-002/apply_r1a7.py (112 annotations, 0 errors).
- Scenario E-HR (new, artificial): game1_start + RAM patch $DC=1 during flight -> home run ->
  sequence 1; fetched bank-13 handler 0/9 + helpers; 1,745 B moved Static -> Observed
  (artificial context) via analysis/pass-002/upgrade_obs.py. Evidence analysis/pass-002/e_hr_1.json,
  traces/pass-002/obs_hr_seed1.json.gz. Natural home run still unobserved.
- Execution coverage (separate metric): Observed code 37,378 B (pass-001 35,479 + redirect e1/e2
  154 + E-HR 1,745).
- Toolkit issues (analysis/toolkit-issues.md): no new issues this pass; TI-001/TI-002 confirmed
  bugs, TI-003 missing feature, TI-004 suspected performance issue (traced E-HR ran ~1 frame/0.4 s).
  None blocking.
- Status: every byte classified; overall incomplete until commentary covers the new code and the
  editorial audit runs. Handoff: analysis/handoffs/round-2-disassembly.md.

### Commentary round 2 (2026-12-08) - complete; editorial audit passed

- Input pass-002 (100.00% classified). Round-1 commentary preserved in analysis/round-1/commentary/;
  fresh baseline via `commentary.py prepare`; names/comments/review carried by physical identity.
- All new pass-002 code/data named and commented; 0 numeric RAM operands; plain @skip 565 -> 13.
  Corrected round-1 readings (jump height $05BA/$05BB, metasprite anchor order, PasswordError).
- review.json 1700/1700 reviewed (1484 carried, 216 round-2), 2358 units.
- commentary/verification.json and commentary/audit.json: ok=true, byte_identical=true,
  editorial_audit=true. Reading copy commentary/reading-after.asm.
- Handoff analysis/handoffs/round-2-commentary.md
  - R2 redirect: done (attempt analysis/redirect/r2-b3); whole-map trace cross-check clean except L-015 ($D780 data->code RTS, ready/high); L-016/L-017 data-type refinements (ready/low); L-018 ($9B99 mid-instruction branch) rejected as original unreachable quirk; no reversions recommended. Handoff analysis/handoffs/round-2-redirect.md
  - R3 disassembly: done, checkpoint pass-003 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-015 (0x1D790 data->code RTS), L-016, L-017 applied; L-018 stays rejected. Handoff analysis/handoffs/round-3-disassembly.md
  - R3 commentary: complete; round-2 commentary preserved at analysis/round-2/commentary/; commentary/audit.json ok, editorial_audit=true, byte-identical, 1,709 regions; 0 plain @skip. Raised: bank 5 $AE62 (0x16E72, 60 B data) decodes as coherent code (likely dead). Handoff analysis/handoffs/round-3-commentary.md
  - R3 redirect: done (attempt analysis/redirect/r3-c5); L-019 bank-5 $AE62 0x16E72+60 data->code (ready/high); L-020 bank-1 $BAD4 and L-021 bank-0 $B24A data role relabels (ready/low); hidden-code sweep of all PRG data: 7 other candidates rejected. Handoff analysis/handoffs/round-3-redirect.md
  - R4 disassembly: done, checkpoint pass-004 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-019 (0x16E72+60 data->code), L-020, L-021 applied. Handoff analysis/handoffs/round-4-disassembly.md
  - R4 commentary: complete; round-3 commentary preserved at analysis/round-3/commentary/; commentary/audit.json ok, byte-identical, 1,710/1,710 regions; no new structural questions. Handoff analysis/handoffs/round-4-commentary.md
  - R4 redirect: done (attempt analysis/redirect/r4-d9); 0 bytes proposed, no ready leads; regression re-run clean; Seq1 handlers 1-4,6 and loss path observed (artificial). Coordinator inspected rejection review: sound. Handoff analysis/handoffs/round-4-redirect.md
  - Final acceptance (coordinator): map/store validate ok; commentary verify + audit ok/byte-identical (1,710/1,710, editorial_audit true). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Handoff analysis/handoffs/final.md (redirect questions: $D780 scene-0 RTS in data,
  $9B99 -> $9B2E branch anomaly, typed tables in generic data).

### Redirect round 2 (attempt analysis/redirect/r2-b3, 2026-12-08) - ended normally, not interrupted
- Input checkpoint pass-002 (100.00%, 262160/262160). No map/state/source/commentary changes.
- Added L-015 (ready, 1 B Data->Code $D780 scene-0 RTS; artificial fetch e2.json), L-016/L-017
  (ready, low: typed table extents, Data->Data), L-018 (rejected: $9B2E latent bug); updated
  L-005/L-006/L-013. Whole-map trace/flow audit clean apart from those two items.
- Recommendation: short disassembly round for L-015 (+optional L-016/L-017), commentary refresh,
  then final acceptance. Handoff analysis/handoffs/round-2-redirect.md
  - R3 disassembly: done, checkpoint pass-003 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-015 (0x1D790 data->code RTS), L-016, L-017 applied; L-018 stays rejected. Handoff analysis/handoffs/round-3-disassembly.md
  - R3 commentary: complete; round-2 commentary preserved at analysis/round-2/commentary/; commentary/audit.json ok, editorial_audit=true, byte-identical, 1,709 regions; 0 plain @skip. Raised: bank 5 $AE62 (0x16E72, 60 B data) decodes as coherent code (likely dead). Handoff analysis/handoffs/round-3-commentary.md
  - R3 redirect: done (attempt analysis/redirect/r3-c5); L-019 bank-5 $AE62 0x16E72+60 data->code (ready/high); L-020 bank-1 $BAD4 and L-021 bank-0 $B24A data role relabels (ready/low); hidden-code sweep of all PRG data: 7 other candidates rejected. Handoff analysis/handoffs/round-3-redirect.md
  - R4 disassembly: done, checkpoint pass-004 verified; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-019 (0x16E72+60 data->code), L-020, L-021 applied. Handoff analysis/handoffs/round-4-disassembly.md
  - R4 commentary: complete; round-3 commentary preserved at analysis/round-3/commentary/; commentary/audit.json ok, byte-identical, 1,710/1,710 regions; no new structural questions. Handoff analysis/handoffs/round-4-commentary.md
  - R4 redirect: done (attempt analysis/redirect/r4-d9); 0 bytes proposed, no ready leads; regression re-run clean; Seq1 handlers 1-4,6 and loss path observed (artificial). Coordinator inspected rejection review: sound. Handoff analysis/handoffs/round-4-redirect.md
  - Final acceptance (coordinator): map/store validate ok; commentary verify + audit ok/byte-identical (1,710/1,710, editorial_audit true). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Handoff analysis/handoffs/final.md. No new toolkit issues.

### Pass pass-003 (round 3, disassembly, 2026-12-08) - ended normally; classification complete, ROM work incomplete (commentary refresh pending)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: state restored from analysis/state.json (pass-002, backup analysis/pass-003/state.before.json);
  ready leads L-015..L-017 from analysis/handoffs/round-2-redirect.md. Baseline not recreated.
- Checkpoint: `pass-003` -> maps/pass-003.json (sha256 c8aaa6cc...ab28, = maps/current.json),
  generated/pass-003, analysis/pass-003-verification.json: ok=true, byte_identical=true.
  map.validate ok; analysis/state.json saved; maps/current.json exported. Server stopped.
- Composition: Code 55,402 B (Observed 37,378; Static 18,024), Data 70,040 B (incl. header),
  Padding 5,630, Text 16, Image (CHR) 131,072, Unknown 0; 1,709 regions (was 1,700).
- Per-bank (8K PRG bank: code / data+text+padding / unknown): identical to pass-002 except
  bank 14 (0x1C010-0x1E00F) 7,695 / 497 / 0 (was 7,694 / 498). All other banks and CHR unchanged,
  unknown 0 everywhere (analysis/pass-003/stats.txt).
- Only kind change: 0x1D790 (1 B) Data -> Code. Other edits are Data -> Data splits/typing.
- Lead outcomes: L-015 verified+applied (Static, artificial fetch noted separately); L-016
  verified+applied; L-017 verified+applied (B_L1/C_L1 domains independently proven from player
  records); L-018 rejection reviewed, unchanged. Tool: analysis/pass-003/apply.py (asserts all checks).
- No gameplay this pass (no concrete open question needed it; scenarios.json unchanged).
- Toolkit issues (analysis/toolkit-issues.md): no new issues this pass; TI-001..TI-004 unchanged.
- Status: every byte classified; incomplete until commentary refreshes the changed regions.
  Handoff: analysis/handoffs/round-3-disassembly.md.

### Commentary round 3 (2026-12-08) - complete; editorial audit passed (final acceptance)
- Input pass-003 (100.00% classified, 0 unknown). Round-2 commentary preserved in full at
  analysis/round-2/commentary/; fresh baseline prepared; names/comments/review carried by
  physical identity (1,693 entries carried, 148 re-read after text changes, 16 new/split).
- Applied L-015/L-016/L-017 ranges in source (SceneFrame_None code, HitPower tables, bank-5
  batter pointer tables as symbolic .word); documented $9B99 off-by-one; renamed the last 13
  plain @skip/@join labels; fixed concrete gaps (pointer-loaded data notes, park map sets A-F,
  bank-6 sound layout, bank-header formatting).
- commentary.py verify ok/byte_identical; read refreshed; audit ok (1709 regions, 2366 units,
  editorial_audit=true). Redirect question: bank-5 $AE62 code-like data fragment.
  Handoff: analysis/handoffs/round-3-commentary.md.

### Redirect round 3 (2026-12-08) - attempt analysis/redirect/r3-c5
- Input pass-003 (100.00%, 0 unknown); research records only, nothing else modified.
- Ready: L-019 (high, 0x16E72+60 Data->Code, bank ctx [10,11,14,15]); L-020/L-021 (low, Data->Data
  role/extent for bank-1 $BAD4 and bank-0 $B24A). Static scan of all PRG data for integrated code:
  no other candidate survives. Handoff: analysis/handoffs/round-3-redirect.md.

### Pass pass-004 (round 4, disassembly, 2026-12-08) - ended normally; classification complete, ROM work incomplete (commentary refresh pending)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: state restored from analysis/state.json (pass-003; backup analysis/pass-004/state.before.json);
  ready leads L-019..L-021 from analysis/handoffs/round-3-redirect.md. Baseline not recreated.
- Checkpoint: `pass-004` -> maps/pass-004.json (sha256 534c5b67...33d6, = maps/current.json),
  generated/pass-004, analysis/pass-004-verification.json: ok=true, byte_identical=true.
  map.validate ok; analysis/state.json saved; maps/current.json exported. Server stopped.
- Composition: Code 55,462 B (Observed 37,378; Static 18,084), Data 69,980 B (incl. header),
  Padding 5,630, Text 16, Image (CHR) 131,072, Unknown 0; 1,710 regions (was 1,709).
- Per-bank: identical to pass-003 except 8K bank 11 (0x16010-0x1800F) code 1,454 / data 6,738 / unknown 0
  (was 1,394 / 6,798). Unknown 0 in every bank (analysis/pass-004/stats.txt).
- Only kind change: 0x16E72-0x16EAD (60 B, $AE62, ctx [10,11,14,15]) Data -> Code (Static 0.85, reachability
  unknown). L-020/L-021 are Data -> Data splits/typing (0 classification bytes).
- Lead outcomes: L-019, L-020, L-021 independently reviewed, verified and applied (analysis/pass-004/apply.py
  asserts the ROM checks). r2-b3 audit.py re-run (analysis/pass-004/audit.txt): 0 nonterminal code runs,
  0 unofficial/BRK, 0 data reads into code; only the known L-018 $9B99 quirk.
- No gameplay this pass (no concrete open question needed it; scenarios.json unchanged).
- Toolkit issues (analysis/toolkit-issues.md): no new issues this pass; TI-001..TI-004 unchanged.
- Status: every byte classified; incomplete until commentary refreshes the changed regions.
  Handoff: analysis/handoffs/round-4-disassembly.md.

### Commentary round 4 (2026-12-08) - complete (final acceptance)
- Baseline pass-004 (maps unchanged by commentary); round-3 commentary preserved in analysis/round-3/commentary/.
- Current-source readability complete: pass-004 ranges commented ($AE62 fragment as code in LoadBatterLook;
  PitcherSpriteTable/Data, BatteryPose*; FieldSelectNametable, DraftNametable, batting-view screen data);
  carried defects fixed (DrawBigSprite format, Outs alias, renames, PlayerRecords/TeamNameTiles, 22 small tables).
- commentary.py verify ok/byte_identical; read refreshed; audit ok (1,710 regions, 2,370 units, editorial reviewed).
- Classification unchanged at 100.00%. Handoff: analysis/handoffs/round-4-commentary.md.

### Redirect round 4 (2026-12-08) - attempt analysis/redirect/r4-d9 - ended normally, not interrupted
- Input pass-004 (100.00%, 0 unknown; commentary round 4 audit ok). Research records only; map/state/source/
  commentary/ROM/toolkit untouched; servers stopped.
- Regression re-runs clean (audit, codescan x4, wordrefs/wordmix). Artificial tests: Seq-1 with bases loaded (handlers
  1-4,6 executed via selector; handler 8 unselectable by PlaceSequenceRunners), forced scene $0F (no natural producer),
  loss milestone visited (score sign -> rules sign -> replay). L-013 lone RTS: no references.
- Ready leads: none. Added L-022 (deferred, provenance only); updated L-005 (ready->deferred), L-006, L-011, L-013.
  Recommendation: final acceptance. Handoff: analysis/handoffs/round-4-redirect.md.
