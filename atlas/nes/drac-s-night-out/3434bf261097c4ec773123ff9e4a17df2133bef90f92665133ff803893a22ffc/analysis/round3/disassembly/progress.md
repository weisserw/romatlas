
## Round 3 disassembly — one pass complete, ROM incomplete

ROM classification: 86.47% (226679 / 262160 bytes classified; 35481 bytes unknown).

Accepted R2-001..004 combined connected batch after independent raw-ROM container/consumer/bank review and redecoding every candidate group: 10349 code + 48144 data = 58493 unique new bytes; 233 new regions. All 969 existing regions preserved exactly; all 1202 current regions carry evidence. 234 exact unknown spans at analysis/round3/disassembly/unknown-complement.json. Raw fallback excluded.

 | Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1000 | 7074 | 8074 | 118 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 5708 | 233 | 5941 | 2251 |
| PRG 5 | 1975 | 2090 | 4065 | 4127 |
| PRG 6 | 5333 | 248 | 5581 | 2611 |
| PRG 7 | 1414 | 2183 | 3597 | 4595 |
| PRG 8 | 929 | 0 | 929 | 7263 |
| PRG 9 | 143 | 4809 | 4952 | 3240 |
| PRG 10 | 1435 | 4809 | 6244 | 1948 |
| PRG 11 | 0 | 7456 | 7456 | 736 |
| PRG 12 | 1257 | 2379 | 3636 | 4556 |
| PRG 13 | 536 | 7378 | 7914 | 278 |
| PRG 14 | 6825 | 327 | 7152 | 1040 |
| PRG 15 | 2862 | 2612 | 5474 | 2718 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Independent review: analysis/round3/disassembly/review.md, data-review.json, reproduced graphics/object/sprite containers, map-tables.json/additional-data.json, inspected-decodes.json, accepted-code-contexts.json and new-regions.json. Wrong-table-origin rejected artifacts remain excluded and preserved. Shared physical A40E..A410 remains Code, with pointer dual-use explanation. Fixed lower null slots authorize instruction fetch only; local banked data contracts independently checked. Static provenance throughout; no new execution/natural reachability claims. Full existing commentary/source untouched; round2/commentary/handoff.md remains carry baseline.

All ready lead outcomes verified, history appended; no unchanged replay. Existing ending/both transformations and broad milestones reused from scenarios/gameplay evidence. Supported connected direct/finite indirect paths accepted together; remaining mixed bytes need new local entry/consumer/bank proofs. Ordinary easy-gain handoff, not terminal exhaustion. Full current-source commentary then redirect required; editorial audit pending.

map.validate passed. Fresh maps/pass-003-complete.json and generated/pass-003-complete; analysis/pass-003-complete-verification.json ok=true,byte_identical=true. Internal state saved, current map equals checkpoint SHAc8db1704d42ce49e7e7c3c68a1dd6990c7224e6500964ce3883439c2cc31166b. Input ROM SHA unchanged3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc. Initial annotation serialization lacked required cpu field; server rejected before any persisted mutation; corrected view metadata and full apply succeeded. No toolkit bug inferred.

NES-001 unchanged; no new toolkit issues found; see analysis/toolkit-issues.md. No live server/writers, toolkit edits, archive execution, cleanup/deletion or publication.
