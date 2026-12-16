# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 evidence and lead outcomes

ROM classification: 72.41% (118647 / 163856 bytes classified; 45209 bytes unknown).

Header: 16/16 classified. Physical 8 KiB banks (file offsets include header):

| Section/bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 156 | 156 | 8036 |
| PRG 5 | 898 | 232 | 1130 | 7062 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 849 | 1163 | 2012 | 6180 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 247 | 0 | 247 | 7945 |
| PRG 13 | 929 | 0 | 929 | 7263 |
| PRG 14 | 4221 | 37 | 4258 | 3934 |
| PRG 15 | 3172 | 231 | 3403 | 4789 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Structural totals: 10316 code; 108331 non-code. All 237 regions have nonempty evidence annotations. This is separate from source readability: commentary has not yet run. Durable runtime evidence union: 4054 unique physical instruction starts / 8795 instruction bytes, including artificial scenarios; not whole-ROM execution coverage. Code classification includes statically inferred paths and does not claim each byte executed naturally.

Verified baseline and pass checkpoint: maps/baseline.json, generated/baseline, analysis/baseline-verification.json; maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json. map.validate and stock map validation passed; ca65/ld65 generated assembly rebuilt byte-identically; unchanged input SHA256 3e2872c000e97f052b3092e03be2071adca572173cbdc90f48dc9148f06f8450. Current internal state analysis/state.json; portable map maps/current.json. Only supported ROM-free map is a sharing deliverable; source/snapshots/evidence remain local.

Evidence and outcome: reset/NMI/IRQ vectors inspected, observed startup/title and park gameplay, supported RAM debug flag plus controller2 A/B used for later stage and Hyde. Cemetery stage5 and fence stage6 initialized with RAM1A/1B=5/5 and6/6, matching distinct frames. Hyde dark-world monster frame confirmed; exercised left+Up+B. Other short-pulse target experiments did not consistently initialize intended stages and are marked attempted. Ending shortcut from stage6 entered bank4 ending path; bounded delay-skip replay interrupted by server process termination before final frame. Ending/credits and boss remain unverified.

Data evidence: iNES header, declared CHR pattern storage; full FF banks0-3; visually repeated scene/tile index/attribute/pointer content banks6-9, planar graphics/palette content bank11 after practical inspection, plus eight exact uniform runs and14-byte debug sequence bounded by CPX0E consumer. Mixed-format banks use generic Data, not invented schemas. Classified from non-code content and exact boundaries, not lack of execution. Full code candidate graph anchored to contextual fetch roots; boundaries/decoded listing inspected, no overlapping instruction spans or KIL/unofficial/BRK anomalies.

Artifacts: round1/candidate-review-final.txt, candidates-final.json, contexts-initial.json, contexts-final.json, prg-pattern-review.txt, debug-flag-review.json, rpc.jsonl, metrics.json, unknown.json, uniform-classified.json. Reproducible routes and status in scenarios.json and gameplay.md. Earlier interrupted helper inspection remains preserved, superseded by candidate-review-complete/final. Local helper request race fixed atomically; server process exit143 during final replay is not identified as a toolkit defect.

Leads: no initial leads existed. R1-L1 title/debug contract verified; R1-L2 stage/form transitions partially verified (ending/boss deferred); R1-L3 bank-aware inline dispatch/connected handlers ready for redirect; R1-L4 audio interpreter/table/stream boundaries ready for redirect. Remaining mixed banks4/5/10/12-15 need supported static paths and bounded data review. Unknown complement exact in round1/unknown.json; no terminal exhaustion claim. Further natural play not required before investigating these concrete structural avenues.

Toolkit: no toolkit issues found; persistent report analysis/toolkit-issues.md.

## Round 2 disassembly completed — incomplete

ROM classification: 99.98% (163820 / 163856 bytes classified; 36 bytes unknown).

Accepted24,315 new code +20,858 new data =45,173 bytes from independent review of the ready batch. Totals: 34631 code; 129189 non-code. All annotations evidence-backed; new provenance Static, with explicit CPU execution views for code. Prior classified regions and original ROM unchanged. Natural reachability and execution metrics remain separate; no runtime replay was required for unchanged saved evidence.

| Section/bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 1940 | 6252 | 8192 | 0 |
| PRG 5 | 2745 | 5447 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 1313 | 6860 | 8173 | 19 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 6801 | 1387 | 8188 | 4 |
| PRG 13 | 7428 | 764 | 8192 | 0 |
| PRG 14 | 7440 | 746 | 8186 | 6 |
| PRG 15 | 6964 | 1221 | 8185 | 7 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

R1-L3/L4/L5/L6 verified. Independent configured-binary decode checks10,768 exact instructions in230 groups, no overlap,305 supplemental reference operands re-resolved and22 helper ABI bodies inspected (447 incremental bytes). Dispatch stack/table/mapper contracts, complete audio grammar, bounded non-code patterns, graphic renderings and shared arithmetic/OAM continuations support acceptance. Full rationale round2/review.md; exact accepted-ranges.json, candidate-decode.json, helper-decode.json, mechanical-review.json. Nine exact residuals in round2/unknown.json and metrics.json preserve36 ambiguous bytes; no neighboring batch rejected.

Existing progression checklist reviewed: startup/park, later cemetery/final stage, Hyde/projectile, wedding/terminal ending visited; boss attempted. Reuse scenarios.json/gameplay.md and redirect runtime evidence. R1-L2 remains specifically blocked for missing boss encounter-stream/progression contract; no arbitrary RAM replay. This pass exhausts the ready structural batch without claiming terminal exhaustion. Next commentary migrates existing readable source across all current classification, then redirect reviews exact residuals with policy safeguards.

map.validate and checkpoint map validation passed; fresh maps/pass-002.json and generated/pass-002 rebuild byte-identically (analysis/pass-002-verification.json). analysis/state.json and maps/current.json saved. Existing commentary/source and historical files retained; no whole-current-source readability claim for new bytes until next commentary. ROM hash unchanged. No toolkit edits or new toolkit issues; confirmed nonblocking NES-001 remains in analysis/toolkit-issues.md with buttons-array workaround. No archive, publication or cleanup. Disk28GiB free at review; round2 durable selected evidence retained. Handoff: analysis/handoff-disassembly-round2.md.
