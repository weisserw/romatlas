# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log (goal.md orchestration)

- 2026-12-07: Orchestration started from fresh workspace (no baseline, no handoffs).
- Round 1, phase: disassembly (prompts/disassembly.txt) — STARTED. Input checkpoint: none (baseline to be created). Phase handoff expected at analysis/handoffs/round-01-disassembly.md.

## Round 1 disassembly pass (2026-12-07) — incomplete

- Baseline created: maps/baseline.json, generated/baseline (verify ok, byte_identical; raw export only).
- Checkpoint: **round-01-disassembly** — maps/round-01-disassembly.json, generated/round-01-disassembly,
  analysis/round-01-disassembly-verification.json: ok=true, byte_identical=true,
  map sha256 6cdba8a6a0efff6cf2b768243b5628e85b27c9739af3e4229058b130a2c9ed0d. State: analysis/state.json; export maps/current.json (validated).

ROM classification: 43.01% (56385 / 131088 bytes classified; 74703 bytes unknown).

| Region | Classified | Unknown | Kinds |
| --- | ---: | ---: | --- |
| iNES header (0x0000-0x000F) | 16 | 0 | Data |
| 16K bank 0 (8K 0-1) | 9,728 | 6,656 | Data 9,728 |
| 16K bank 1 (8K 2-3) | 7,424 | 8,960 | Data 7,424 |
| 16K bank 2 (8K 4-5) | 10,496 | 5,888 | Data 10,496 |
| 16K bank 3 (8K 6-7) | 2,409 | 13,975 | Code 2,375, Data 34 |
| 16K bank 4 (8K 8-9) | 186 | 16,198 | Code 186 |
| 16K bank 5 (8K 10-11) | 1,329 | 15,055 | Code 1,317, Data 12 |
| 16K bank 6 (8K 12-13) | 11,772 | 4,612 | Code 11,586, Data 186 |
| 16K bank 7 fixed (8K 14-15) | 13,025 | 3,359 | Code 12,946, Data 79 |

Totals: Code 28,410 B (Observed regions 12,033 B; Static 16,377 B); Data 27,975 B (27,648 B observed-read page runs,
327 B static tables/header/vectors). 399 regions. Execution coverage (separate metric): 5,729 unique executed ROM
opcode addresses over title, land select and all five land starts (~4,200 traced frames).

Evidence/method: analysis/investigation.md (round 1); tools and data under analysis/round-01/. Scenarios:
analysis/scenarios.json (S01-S03 visited; bosses/ending deferred). Leads produced L-R1-01..06 (analysis/leads.json); none consumed (fresh workspace).
Toolkit: 2 findings (TK-001 confirmed bug: NES emulator.input ignores documented button/pressed; TK-002 missing
feature: NES static discovery stops at every JSR/indexed store) — see analysis/toolkit-issues.md. Not blocking.
Status: incomplete (74,703 bytes unknown). Handoff: analysis/handoffs/round-01-disassembly.md.
- Round 1 disassembly — COMPLETE. Output checkpoint round-01-disassembly (verified byte-identical). ROM classification: 43.01% (56385 / 131088 bytes classified; 74703 bytes unknown). Leads produced L-R1-01..06; none consumed. Handoff analysis/handoffs/round-01-disassembly.md. Percentage printed to user.
- Round 1, phase: commentary (prompts/commentary.txt) — STARTED on checkpoint round-01-disassembly. Handoff expected at analysis/handoffs/round-01-commentary.md.
- Round 1 commentary — COMPLETE (worker). All classified source commented/labeled (398 routines,
  1,228 branch labels, 221 table labels, symbolic operands); review.json 496/496 reviewed, 596 units,
  editorial audit pending. Fresh verify byte_identical=true (analysis/round-01-commentary-verification.json);
  reading copy refreshed. ROM classification unchanged 43.01%. Handoff analysis/handoffs/round-01-commentary.md.
- Round 1 commentary — COMPLETE (worker-reported: all classified source in banks 3–7 named/commented; 496/496 review entries; fresh byte-identical verification analysis/round-01-commentary-verification.json; reading copy refreshed; final editorial audit reserved for archive). Handoff analysis/handoffs/round-01-commentary.md.
- Round 1, phase: redirect (prompts/redirect.txt) — STARTED. Handoff expected at analysis/handoffs/round-01-redirect.md; research under analysis/redirect/<attempt-id>/.
- Round 1 redirect (attempt r01-a) — COMPLETE. Input checkpoint round-01-disassembly; no map changes. Proposed roles for
  74,701/74,703 unknown bytes (73,710 data, 991 code; $8512-$8513 retained unknown) in
  analysis/redirect/r01-a/unknown-ledger.json. Ready leads: L-R1-01, L-R1-02, L-R1-04, L-R1-05, L-R1-06 (updated),
  L-R2-01, L-R2-02 (new); L-R1-03 reachability only. Artificial runs E1-E3 (death path, final sequence, preset warps).
  Handoff analysis/handoffs/round-01-redirect.md. Recommendation: disassembly round 2.
- Round 1 redirect (attempt r01-a) — COMPLETE. Ready leads: L-R1-01, L-R1-02, L-R1-04, L-R1-05, L-R2-01, L-R2-02 (+ L-R1-06 shape-only, L-R1-03 gameplay). Proposed roles for 74701/74703 unknown bytes (ledger analysis/redirect/r01-a/unknown-ledger.json). Residual: bank 3 $8512-$8513. Recommendation: another disassembly round. Handoff analysis/handoffs/round-01-redirect.md.
- Round 2, phase: disassembly — STARTED from checkpoint round-01-disassembly + commentary round 1. Handoff expected analysis/handoffs/round-02-disassembly.md.
- Round 2 disassembly — COMPLETE (worker). Checkpoint round-02-disassembly verified byte-identical. ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). Leads L-R1-01/02/04/05/06, L-R2-01/02 verified; L-R1-03 advanced (bosses+ending visited, artificial). Handoff analysis/handoffs/round-02-disassembly.md.

## Round 2 disassembly pass (2026-12-07) — incomplete (2 bytes unknown)

- State restored from analysis/state.json (round-1 classifications preserved); 129 regions annotated; map.validate ok;
  saved analysis/state.json; exported maps/current.json.
- Checkpoint: **round-02-disassembly** — maps/round-02-disassembly.json, generated/round-02-disassembly,
  analysis/round-02-disassembly-verification.json: ok=true, byte_identical=true,
  map sha256 206d783e390eaf296e108abd2d20a21b5c7279851dbadf8f845e17c2dc05d093.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Region | Classified | Unknown | Kinds |
| --- | ---: | ---: | --- |
| iNES header (0x0000-0x000F) | 16 | 0 | Data 16 |
| 16K bank 0 (8K 0-1) | 16,384 | 0 | Data 16,384 |
| 16K bank 1 (8K 2-3) | 16,384 | 0 | Data 16,384 |
| 16K bank 2 (8K 4-5) | 16,384 | 0 | Data 16,384 |
| 16K bank 3 (8K 6-7) | 16,382 | 2 | Code 2,375, Data 14,007 |
| 16K bank 4 (8K 8-9) | 16,384 | 0 | Code 242, Data 16,142 |
| 16K bank 5 (8K 10-11) | 16,384 | 0 | Code 1,317, Data 15,067 |
| 16K bank 6 (8K 12-13) | 16,384 | 0 | Code 11,599, Data 4,785 |
| 16K bank 7 fixed (8K 14-15) | 16,384 | 0 | Code 13,868, Data 2,516 |

Totals: Code 29,401 B (Observed 12,033; Static 17,368); Data 101,685 B (Observed reads 27,648; Static 74,037). 528 regions.
Rounded 100.00% is NOT completion: bank 3 $8512-$8513 (phys 0x0D522-0x0D523) remain unknown (code vs data ambiguous).
Leads: L-R1-01, L-R1-02, L-R1-04, L-R1-05, L-R1-06, L-R2-01, L-R2-02 verified and consumed; L-R1-03 advanced
(all 5 boss rooms + ending scene visited via RAM shortcuts, artificial). No new leads. Evidence: analysis/investigation.md
(round 2), analysis/round-02/. Scenarios S04/S05 visited, S08 deferred.
Toolkit: no new toolkit issues found this pass; existing TK-001/TK-002 unchanged (analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-02-disassembly.md.
- Round 2 disassembly — COMPLETE. Checkpoint round-02-disassembly (verified byte-identical). ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). Consumed/verified L-R1-01, L-R1-02, L-R1-04, L-R1-05, L-R1-06, L-R2-01, L-R2-02; L-R1-03 advanced (bosses + ending scene reached via RAM patches, S04/S05); new deferred S08. Residual unknown bank 3 $8512-$8513. Percentage printed to user. Handoff analysis/handoffs/round-02-disassembly.md.
- Round 2, phase: commentary — STARTED (rebase onto round-02-disassembly). Handoff expected analysis/handoffs/round-02-commentary.md.
- Round 2 commentary — COMPLETE (round-1 commentary preserved at analysis/round-01/commentary/; fresh baseline from round-02-disassembly; 529/529 review entries; fresh byte-identical verification analysis/round-02-commentary-verification.json; reading copy refreshed; round-1 semantic errors corrected). Redirect questions: ObjSpeedTable $F330 index-2 overread; 8 uncalled routines; bank 3 $8512-$8513; map 6 bank-0 graphics table oddity. Handoff analysis/handoffs/round-02-commentary.md.
- Round 2, phase: redirect — STARTED. Handoff expected analysis/handoffs/round-02-redirect.md.
- Round 2 redirect (attempt r02-a) — COMPLETE. No byte changes proposed. Ready leads L-R3-01 (thief speed read reuses code bytes $F332-$F333, note), L-R3-02 (8 uncalled routines stay code; $E521 confidence 0.6→0.8), L-R3-03 (map-6/sub-map commentary correction); L-R1-03 verified (boss-clear + full ending observed under RAM patches). L-R3-04 ($8512-$8513) blocked with rejection review. Handoff analysis/handoffs/round-02-redirect.md.
- Coordinator rejection-review check (2026-12-07): inspected review for $8512-$8513 (bytes follow `jmp $8228`, fall into referenced entry $8514 whose `lda ($dc),y` at $8516 overwrites A). Noted refsearch.py docstring claims split lo/hi search but code only does LE words; coordinator independently ran LE-word, target-1 (RTS) and immediate-pair searches for $8511/$8512: all hits are coincidental operands in code ($C186, $D256, $F0BA, $F0BE, $F5D4 zero-page/imm sequences; $FAF9 `lda #$85` is an object-state store). No corrected inference or new test found → review accepted as sound; residual remains unknown.
- Round 3, phase: disassembly — STARTED to apply L-R3-01..03. Handoff expected analysis/handoffs/round-03-disassembly.md.

## Round 3 disassembly pass (2026-12-07) — incomplete (2 bytes unknown)

- State restored from analysis/state.json (round-02 classifications preserved). Edits: evidence notes on regions 506
  (ObjSpeedTable $F330) and 338 (FindSolidObjectX $F332), region 520 ($E521 LatchSlideFromJoypad) confidence 0.6->0.8.
  No offset/length/kind changes. map.validate ok; saved analysis/state.json; exported maps/current.json.
- Checkpoint: **round-03-disassembly** — maps/round-03-disassembly.json, generated/round-03-disassembly,
  analysis/round-03-disassembly-verification.json: ok=true, byte_identical=true,
  map sha256 9d554f634b57d903d5ed1b50dc8139d064ebe1fe6376cefffce0b387c43305b2.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Region | Classified | Unknown | Kinds |
| --- | ---: | ---: | --- |
| iNES header (0x0000-0x000F) | 16 | 0 | Data 16 |
| 16K bank 0 (8K 0-1) | 16,384 | 0 | Data 16,384 |
| 16K bank 1 (8K 2-3) | 16,384 | 0 | Data 16,384 |
| 16K bank 2 (8K 4-5) | 16,384 | 0 | Data 16,384 |
| 16K bank 3 (8K 6-7) | 16,382 | 2 | Code 2,375, Data 14,007 |
| 16K bank 4 (8K 8-9) | 16,384 | 0 | Code 242, Data 16,142 |
| 16K bank 5 (8K 10-11) | 16,384 | 0 | Code 1,317, Data 15,067 |
| 16K bank 6 (8K 12-13) | 16,384 | 0 | Code 11,599, Data 4,785 |
| 16K bank 7 fixed (8K 14-15) | 16,384 | 0 | Code 13,868, Data 2,516 |

Totals: Code 29,401 B (Observed 12,033; Static 17,368); Data 101,685 B (Observed 27,648; Static 74,037). 528 regions.
Rounded 100.00% is NOT completion: bank 3 $8512-$8513 (phys 0x0D522-0x0D523) remain unknown.
Leads: L-R3-01, L-R3-02, L-R3-03 verified (0 B; L-R3-03 is a commentary correction recorded in investigation.md);
L-R3-04 blocked, not retried (no new entry evidence). Gameplay milestones not repeated (all visited).
Toolkit: no new toolkit issues found; TK-001/TK-002 unchanged (analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-03-disassembly.md.
- Round 3 disassembly — COMPLETE. Checkpoint round-03-disassembly (verified byte-identical). ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). L-R3-01/02/03 verified; L-R3-04 blocked. Handoff analysis/handoffs/round-03-disassembly.md.
- Round 3 disassembly — COMPLETE. Checkpoint round-03-disassembly (verified byte-identical; annotation/confidence changes only). ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). Consumed L-R3-01, L-R3-02, L-R3-03 (verified); L-R3-04 blocked. Percentage printed to user. Handoff analysis/handoffs/round-03-disassembly.md.
- Round 3, phase: commentary — STARTED. Handoff expected analysis/handoffs/round-03-commentary.md.
- Round 3 commentary — COMPLETE (round-2 commentary preserved at analysis/round-02/commentary/; L-R3-01..03 applied; 529/529 reviewed; verification byte_identical, source sha256 c79f5b19…; reading copy refreshed). Handoff analysis/handoffs/round-03-commentary.md.
- Round 3 redirect — NOT launched: round 3 added no new evidence; r02-a rejection review (accepted by coordinator) stands on unchanged premises; goal.md forbids cycling on unchanged leads.
- TERMINAL HANDOFF (workflow terminated, ROM INCOMPLETE): ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). Residual bank 3 $8512-$8513. Final checkpoint round-03-disassembly. Final editorial audit pending (archive acceptance). archive-options.json written (all analysis/commentary Markdown accounted for). See analysis/handoffs/final-coordinator.md. No archive/cleanup/publish performed.

## Round 4 — user-directed residual fallback (2026-12-07, batch-only exception)

- Authorization: the user explicitly authorized, for this batch only and only when <=10 physical bytes remain
  unclassified, marking the residual bytes as generic Data with UNKNOWN MEANING using Manual provenance. This is a
  user-directed fallback, NOT an observed or statically proven data role, and overrides the workspace rule requiring
  further structural proof for these bytes only. No further redirect research on them.
- Complement verified first (map.load analysis/state.json; analysis.unknown): exactly one range, physical offset
  50466 (0xC522), length 2 = bank 3 CPU $8512-$8513 (16K bank 3 file base 0xC010 + $0512). Total 2 <= 10.
  Correction: earlier notes wrote this as "0x0D522-0x0D523" (progress, round 2/3) and "0x0C512-0x0C513"
  (final-coordinator.md); the correct physical range is 0xC522-0xC523. Bytes unchanged (decode as `lda #$07`).
- Prior ambiguity (preserved, not superseded): bytes lie between `jmp $8228` and referenced entry $8514 (whose
  `lda ($dc),y` overwrites A); no control-flow, LE-word, RTS-1 or immediate-pair reference; never executed in any
  traced run; no data pattern. Code-vs-data remained materially ambiguous (analysis/handoffs/round-02-redirect.md
  rejection review; coordinator check above; lead L-R3-04).
- Annotation: map.annotate region id 529, offset 50466, length 2, kind Data, provenance Manual, confidence 0.5,
  evidence/comment state "user-directed fallback, meaning unknown, not evidence-backed". map.validate ok;
  analysis.unknown total 0; saved analysis/state.json; exported maps/current.json (sha256 8673f67a…50df).
- Checkpoint: **round-04-fallback** — maps/round-04-fallback.json, generated/round-04-fallback,
  analysis/round-04-fallback-verification.json: ok=true, byte_identical=true, map sha256
  8673f67a1f65bea078a7132d88452abb9dad4e7ede9ef158cb5784f26ae150df. ROM unchanged.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — of which 131086 B evidence-backed
(Observed/Static) and **2 B Manual user-directed fallback** (phys 0xC522-0xC523, generic Data, meaning unknown).
Totals: Code 29,401 B (Observed 12,033; Static 17,368); Data 101,687 B (Observed 27,648; Static 74,037; Manual 2). 529 regions.
- Round 4, phase: commentary + final review/editorial audit — STARTED on checkpoint round-04-fallback.
  Handoff expected analysis/handoffs/round-04-commentary-final.md.
- Round 4 commentary + final acceptance — COMPLETE (worker). Round-3 commentary preserved at analysis/round-03/commentary/;
  label Bank3_Unk8512 with manual-fallback note; 5 editorial fixes; commentary.py audit PASSED (529/529 entries,
  895/895 units, editorial_audit=true, byte_identical); source sha256 d2f91afa…50cb;
  analysis/round-04-commentary-verification.json byte_identical. Handoff analysis/handoffs/round-04-commentary-final.md.
- Coordinator independently re-ran commentary.py audit: ok, byte_identical=true, editorial_audit=true. Map/ROM hashes unchanged.
  Fallback record analysis/manual-fallback.md; commentary/editorial-audit.md written.
- FINAL HANDOFF (round 4): ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown), of which
  2 B (0xC522-0xC523) are a Manual user-directed fallback, not evidence-backed. See analysis/handoffs/final-coordinator-round-04.md.
  archive-options.json updated. No archive/cleanup/publish/toolkit edits.


## Image classification correction

Restored 32,768 bytes of Image classification from the prior archive after proving identical PRG contents. Code and reviewed assembly unchanged. See image-classification-correction.md for evidence transfer and verification.
