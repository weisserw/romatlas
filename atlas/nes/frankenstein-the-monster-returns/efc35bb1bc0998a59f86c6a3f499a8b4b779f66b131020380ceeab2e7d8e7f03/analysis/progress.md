# Disassembly progress

Workspace initialized. Baseline created round 1 (maps/baseline.json, generated/baseline,
analysis/baseline-verification.json: byte_identical true). Baseline is raw export only.

## Round 1 disassembly (2026-12-15)

ROM classification: 96.33% (252527 / 262160 bytes classified; 9633 bytes unknown).

- Status: **incomplete** (9,633 PRG bytes unknown; see analysis/investigation.md residual table).
- Checkpoint: `round1-disasm-final` — maps/round1-disasm-final.json, generated/round1-disasm-final,
  analysis/round1-disasm-final-verification.json (ok true, byte_identical true, map sha256
  5e1cba81...). Earlier checkpoint `round1-disasm` is superseded (same map except one 6-byte
  generic-data region at file 0x0404a later returned to unknown, lead R1-L09).
- maps/current.json exported and validated (`romatlas map validate`); analysis/state.json saved.
- By kind: Code 60,166 (Observed 5,470 in regions fully covered by traces; Static 54,696);
  Data 61,289 (Static); Image 131,072 (CHR ROM); 2,072 regions.
- Execution coverage (separate metric): 7,108 unique PRG instruction starts observed across
  scenarios S01-S11 (S11 is artificial RAM-patch state).
- Annotation coverage: every region has evidence text; labels on key routines/structures only.
  Commentary review not yet done.

| Bank (8 KiB PRG) | Code | Data | Unknown |
|---|---|---|---|
| header (16 B) | 0 | 16 | 0 |
| PRG 00 | 60 | 8132 | 0 |
| PRG 01 | 4930 | 2663 | 599 |
| PRG 02 | 4022 | 4073 | 97 |
| PRG 03 | 5116 | 3006 | 70 |
| PRG 04 | 7538 | 586 | 68 |
| PRG 05 | 3821 | 773 | 3598 |
| PRG 06 | 6524 | 1627 | 41 |
| PRG 07 | 7224 | 607 | 361 |
| PRG 08 | 15 | 8177 | 0 |
| PRG 09 | 635 | 6463 | 1094 |
| PRG 10 | 39 | 8153 | 0 |
| PRG 11 | 3200 | 3896 | 1096 |
| PRG 12 | 5558 | 2612 | 22 |
| PRG 13 | 898 | 5141 | 2153 |
| PRG 14 (fixed $C000) | 6394 | 1686 | 112 |
| PRG 15 (fixed $E000) | 4192 | 3678 | 322 |
| CHR 00-15 | 0 | 131072 (Image) | 0 |

Evidence summary: bank-aware static traversal modelling the far-call ($D2F2/$C007 + inline
word, LDA #bank) and inline jump-table dispatch ($D2D0/$C01F) contracts, cross-checked with
observed traces (all 7,108 observed starts on static boundaries, none in data). Generic data by
non-code evidence rules in analysis/investigation.md. Toolkit issues: TK-001 (NES input
parameter mismatch, confirmed bug), TK-002 (NES discovery stops at every JSR/indexed store;
no NES call-profile support; missing feature), TK-003 (trace aggregation ~6x slowdown,
performance) — analysis/toolkit-issues.md. Handoff: analysis/handoffs/round-1-disassembly.md.

## Coordinator log

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | started 2026-12-15 | (none; baseline to create) | — | analysis/handoffs/round-1-disassembly.md | first pass |
| 1 | disassembly | completed (pass incomplete overall) 2026-12-15 | baseline | round1-disasm-final | analysis/handoffs/round-1-disassembly.md | 96.33% classified; 9,633 B unknown; leads R1-L01..R1-L13 |
| 1 | commentary | started 2026-12-15 | round1-disasm-final | — | analysis/handoffs/round-1-commentary.md | ROM classification reported to user: 96.33% |
| 1 | commentary | completed 2026-12-15 | round1-disasm-final | (commentary/source, verify byte_identical) | analysis/handoffs/round-1-commentary.md | all classified source commented (4,643 labels, 1,791 docs, 280 RAM syms); review.json 2128/2128; verification analysis/round1-commentary-verification.json; classification unchanged 96.33% |
| 1 | redirect | started 2026-12-15 | round1-disasm-final + commentary r1 | — | analysis/handoffs/round-1-redirect.md | attempt dir analysis/redirect/r1-a1/ |
| 1 | redirect | completed 2026-12-15 (attempt r1-a1) | round1-disasm-final + commentary r1 | (no map change) | analysis/handoffs/round-1-redirect.md | Methods: consumer index-domain tiling, dispatch-table extent vs selector domain, same-address cross-bank stale-copy test, closed control-flow fragment checks, bounded runtime (S13 natural story skip; S14-S16 artificial boss tour + ending/credits). Outcome: proposals for all 9,633 unknown bytes (data 8,939, code 694): ready RD1-L01..L07, commentary RD1-L08. Recommend new disassembly cycle. |

## Round 1 redirect (attempt r1-a1, 2026-12-15)

Classification unchanged at this point (96.33%; 9,633 B unknown). Every unknown byte now has a
proposal (analysis/redirect/r1-a1/ledger.json); ready leads RD1-L01..RD1-L07 (+ RD1-L08
commentary). Handoff: analysis/handoffs/round-1-redirect.md. Method changes vs round 1: dispatch-table
extents bounded by the companion state table / selector domain instead of stopping at $0000; bank
tails compared byte-wise with other banks at the same CPU addresses (stale build fill); fragment
checks under the closed indirect-jump model; RAM-patch boss/ending tour (scenarios S13-S16).
| 2 | disassembly | started 2026-12-15 | round1-disasm-final | — | analysis/handoffs/round-2-disassembly.md | consumes RD1-L01..L08 |
| 2 | disassembly | completed (classification 100%; editorial/commentary pending) 2026-12-15 | round1-disasm-final | round2-disasm | analysis/handoffs/round-2-disassembly.md | RD1-L01..L07 verified and annotated (L07 $8D1E reworded as reachable); 0 B unknown; verification analysis/round2-disasm-verification.json byte_identical |

## Round 2 disassembly (2026-12-15)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Status: **classification complete; ROM work not complete** — the new regions still need the
  commentary pass (labels/docs, RD1-L08) and the final editorial audit. 100% classification is not completion.
- Checkpoint: `round2-disasm` — maps/round2-disasm.json, generated/round2-disasm,
  analysis/round2-disasm-verification.json (ok true, byte_identical true, map sha256 66f9b219...).
  maps/current.json exported (toolkit map.export) and validated; analysis/state.json saved (2,138 regions).
- Input: round1-disasm-final (96.33%, 9,633 B unknown) + redirect r1-a1 leads RD1-L01..L07.
- Change: +694 B Code (StoryInit_Scene7 66 B Observed; 628 B Static), +8,939 B Data; 5 round-1
  regions replaced (ids 33, 280, 281, 385, 386 -> merged/extended tables).
- By kind: Code 60,860 (Observed 5,536; Static 55,324); Data 70,228; Image 131,072 (CHR).
- Execution coverage (separate metric): unchanged from round 1 + r1-a1 runs; no new runs this pass.
- Tools: analysis/round2-tools/ (v_l01..v_l07.py checks, prune_check.py, apply.py annotation script).

| Bank (8 KiB PRG) | Code | Data | Unknown |
|---|---|---|---|
| header (16 B) | 0 | 16 | 0 |
| PRG 00 | 60 | 8132 | 0 |
| PRG 01 | 4953 | 3239 | 0 |
| PRG 02 | 4097 | 4095 | 0 |
| PRG 03 | 5171 | 3021 | 0 |
| PRG 04 | 7602 | 590 | 0 |
| PRG 05 | 3866 | 4326 | 0 |
| PRG 06 | 6560 | 1632 | 0 |
| PRG 07 | 7249 | 943 | 0 |
| PRG 08 | 15 | 8177 | 0 |
| PRG 09 | 635 | 7557 | 0 |
| PRG 10 | 39 | 8153 | 0 |
| PRG 11 | 3200 | 4992 | 0 |
| PRG 12 | 5571 | 2621 | 0 |
| PRG 13 | 978 | 7214 | 0 |
| PRG 14 (fixed $C000) | 6506 | 1686 | 0 |
| PRG 15 (fixed $E000) | 4358 | 3834 | 0 |
| CHR 00-15 | 0 | 131072 (Image) | 0 |

Lead outcomes: RD1-L01..RD1-L07 verified (details in analysis/leads.json and analysis/investigation.md);
RD1-L08 remains ready for commentary. Toolkit: no new toolkit issues found this pass; existing
TK-001..TK-003 unchanged (analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-2-disassembly.md.
| 2 | commentary | started 2026-12-15 | round2-disasm | — | analysis/handoffs/round-2-commentary.md | ROM classification reported to user: 100.00% (0 unknown) |
| 2 | commentary | completed 2026-12-15 | round2-disasm | round2-disasm (unchanged) | analysis/handoffs/round-2-commentary.md | verify ok, byte_identical true; review 2138/2138, editorial_audit pending |
| 2 | redirect (r2-a1) | completed 2026-12-15 | round2-disasm | round2-disasm (unchanged) | analysis/handoffs/round-2-redirect.md | ready leads RD2-L01 (commentary), RD2-L02 (16,384 CHR bytes Image -> Data); closed RD1-L08, R1-L08, R1-L11, R1-L12 |
| 3 | disassembly | started 2026-12-15 | round2-disasm | — | analysis/handoffs/round-3-disassembly.md | consumes RD2-L02 |

## Round 3 disassembly (2026-12-15)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Status: classification complete. ROM work is not complete: commentary (RD2-L01, RD3-C01) and the final editorial audit remain.
- Checkpoint `round3-disasm`: maps/round3-disasm.json, generated/round3-disasm, analysis/round3-disasm-verification.json
  (ok true, byte_identical true, map sha256 b188f8e4...). maps/current.json exported and validated; analysis/state.json saved (2,205 regions).
- Change: 16,384 bytes Image -> Data (physical 0x3C010-0x4000F). 2 regions removed, 69 added, all others unchanged.
- By kind: Code 60,860 (Observed 5,536; Static 55,324); Data 86,612; Image 114,688.
- Execution coverage was not re-measured. One bounded story run (S25) answered the CHR-read question.
- Leads: RD2-L02 verified with one correction; RD2-L01 ready for commentary; RD3-C01 new, ready for commentary.
- Tools: analysis/round3-tools/. No new toolkit issues found; TK-001..TK-003 unchanged (analysis/toolkit-issues.md).

| Bank (8 KiB) | Code | Data | Image | Unknown |
|---|---|---|---|---|
| header (16 B) | 0 | 16 | 0 | 0 |
| PRG 00 | 60 | 8132 | 0 | 0 |
| PRG 01 | 4953 | 3239 | 0 | 0 |
| PRG 02 | 4097 | 4095 | 0 | 0 |
| PRG 03 | 5171 | 3021 | 0 | 0 |
| PRG 04 | 7602 | 590 | 0 | 0 |
| PRG 05 | 3866 | 4326 | 0 | 0 |
| PRG 06 | 6560 | 1632 | 0 | 0 |
| PRG 07 | 7249 | 943 | 0 | 0 |
| PRG 08 | 15 | 8177 | 0 | 0 |
| PRG 09 | 635 | 7557 | 0 | 0 |
| PRG 10 | 39 | 8153 | 0 | 0 |
| PRG 11 | 3200 | 4992 | 0 | 0 |
| PRG 12 | 5571 | 2621 | 0 | 0 |
| PRG 13 | 978 | 7214 | 0 | 0 |
| PRG 14 | 6506 | 1686 | 0 | 0 |
| PRG 15 | 4358 | 3834 | 0 | 0 |
| CHR 00-13 (each) | 0 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

| Round | Phase | Status | Input | Checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 3 | disassembly | completed 2026-12-15 | round2-disasm | round3-disasm | analysis/handoffs/round-3-disassembly.md | RD2-L02 verified: CHR 14/15 Image -> Data (69 regions); 0 B unknown; byte_identical true |
| 3 | commentary | started 2026-12-15 | round3-disasm | — | analysis/handoffs/round-3-commentary.md | ROM classification reported to user: 100.00% (0 unknown) |
| 3 | commentary | completed 2026-12-15 | round3-disasm | — | analysis/handoffs/round-3-commentary.md | RD2-L01, RD3-C01 verified; docs of all PRG banks re-checked, 208 correcting edits; 2205/2205 regions reviewed; byte_identical true; editorial_audit pending |
| 3 | redirect | started 2026-12-15 | round3-disasm | — | analysis/handoffs/round-3-redirect.md | attempt dir analysis/redirect/r3-a1/ |
| 3 | redirect | completed 2026-12-15 | round3-disasm | — | analysis/handoffs/round-3-redirect.md | RD3-L01 ready (27 commentary entries); no disassembly lead; 476 PRG data regions covered, 0 boundaries/kinds wrong; S26-S28 |
| 4 | disassembly | skipped 2026-12-15 | round3-disasm | round3-disasm | — | no disassembly lead, 0 B unknown; ROM classification 100.00% (262160 / 262160; 0 unknown) unchanged |
| 4 | commentary | started 2026-12-15 | round3-disasm | — | analysis/handoffs/round-4-commentary.md | consumes RD3-L01; ROM classification reported to user: 100.00% |
| 4 | commentary | completed 2026-12-15 | round3-disasm | — | analysis/handoffs/round-4-commentary.md | RD3-L01 verified (27/27); 63 RAM docs, 33 sound docs corrected, 151 block comments, 109 dispatch tables labelled; 2205/2205 regions reviewed; byte_identical true; editorial_audit pending |
| 4 | redirect | not needed 2026-12-15 | round3-disasm | — | commentary/editorial-audit.md | 0 B unknown, no ready or open lead; remaining open meanings (commentary/uncertainties.md) have no known caller, creator or entrance to follow |
| final | editorial audit | completed 2026-12-15 | round3-disasm | commentary/audit.json | commentary/editorial-audit.md | 2205/2205 regions, 2277 units, byte_identical true |

## Terminal handoff (2026-12-15): whole ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Code 60,860, Data 86,612, Image 114,688 bytes. Checkpoint round3-disasm (maps/round3-disasm.json,
maps/current.json, analysis/state.json). Commented source: commentary/source/, reading copy
commentary/reading-after.asm. Audit: commentary/audit.json, commentary/editorial-audit.md.
archive-options.json is prepared; no archive, cleanup or publication was run.
