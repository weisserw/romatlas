# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — completed easy-gain pass, ROM incomplete

Validated image: iNES/MMC1,16 physical8KiB PRG banks and16 CHR banks, no trainer. Reset/NMI/IRQ words at physical0x2000A..0x2000F are $C06A/$C000/$C099; effective reset banks[0,1,14,15]. Vector discovery conservatively stops stores/calls. Observed-context rooted discovery and bounded direct-JSR entry closure (three depths:326/15/4 seeds) establish connected static paths without pretending call returns preserve banks. Every accepted code group was decoded at its explicit CPU view; zero candidate-boundary conflicts. See round1/inspected-decodes.json, ending-inspected-decodes.json, root-candidates.json, call-candidates.json. No fabricated execution views or RAM upload-origin inference.

Data: iNES header16; vectors6; engine state descriptor253-byte interval0x1C1AF..0x1C2AB; CHR128KiB. Eleven21-byte descriptor records plus22-byte pointer table fit independent pointer deltas, dispatcher consumers and code boundary$C29C. Runtime confirms multiple distinct state meanings; remaining selector reachability separate. Uniform00/FF PRG runs classified only on conservative interiors after checking neighbors/candidate conflicts and available decoded references. Exact20-run physical intervals and reference review in round1/uniform-reference-review.json; three boundary bytes retained unless independently classified. No fill-generator or specific semantic claim for these generic data interiors. Unknown is not used merely for absent data semantics.

Gameplay evidence/recipes: scenarios.json and round1/*.py. Earlier driver/inputs single-button calls were ignored (NES-001); preserve them as failed-control evidence, not natural progression. Correct held arrays visibly move Drac, descend stairs and interact with enemies. RAM-patched round2/5, village, carriage, room/basement, bonus and Game Over establish artificial execution only. Exact patches are scripted and use supported state request$01C0; no PC edits. Final bounded bedroom/basement interactions do not prove ending; ending and transformation state contracts are useful next research. No endless arbitrary-RAM search.

Final outcome: 153,751/262,160 bytes classified (58.65%); 108,409 unknown in264 intervals. Per-bank counts and metrics in progress.md and round1/classification.json. Final verified checkpoint analysis/pass-001-final-verification.json; map maps/pass-001-final.json; current internal state analysis/state.json. Byte-identical rebuilding is fidelity only. No full-source commentary/editorial work performed. This is an ordinary easy-gain handoff, not terminal method exhaustion; no terminal rejection review asserted. Strong concrete redirect leads below remain open.

Toolkit: NES-001 confirmed input documentation discrepancy, suspected silent-parameter-validation defect; bounded workaround succeeded. No blockers. analysis/toolkit-issues.md retained. ROM/toolkit unchanged, no publication/archive/deletion.

## Round 2 disassembly — completed single pass, ROM incomplete

ROM classification: 64.15% (168186 / 262160 bytes classified; 93974 bytes unknown).

Accepted R1-001/002/003 combined batch after independent contextual decoding and raw-ROM format/boundary checks:1994 code bytes and12423 data bytes; connected generic FF suffix boundary completion adds18 data bytes. Total gain14435,133 added regions. All969 current classified regions carry evidence; all836 prior regions preserved exactly. Unknown complement has293 spans: analysis/round2/disassembly/unknown-complement.json. Unique physical union counted; raw fallback excluded.

| Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 0 | 12 | 8180 |
| PRG 1 | 506 | 1462 | 1968 | 6224 |
| PRG 2 | 0 | 0 | 0 | 8192 |
| PRG 3 | 0 | 214 | 214 | 7978 |
| PRG 4 | 2407 | 0 | 2407 | 5785 |
| PRG 5 | 550 | 442 | 992 | 7200 |
| PRG 6 | 2322 | 0 | 2322 | 5870 |
| PRG 7 | 517 | 2163 | 2680 | 5512 |
| PRG 8 | 929 | 0 | 929 | 7263 |
| PRG 9 | 143 | 743 | 886 | 7306 |
| PRG 10 | 1370 | 0 | 1370 | 6822 |
| PRG 11 | 0 | 7456 | 7456 | 736 |
| PRG 12 | 1257 | 0 | 1257 | 6935 |
| PRG 13 | 536 | 4057 | 4593 | 3599 |
| PRG 14 | 6173 | 307 | 6480 | 1712 |
| PRG 15 | 2358 | 1174 | 3532 | 4660 |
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

Evidence: analysis/round2/disassembly/data-review.json,inspected-decodes.json,accepted-code-contexts.json,new-regions.json,connected-tail-ranges.json; primary redirect artifacts preserved. Castle split arrays independently checked high-before-low physical order; rejected batch2 wrong-bank graph remains excluded. C905/C791 banks0/1 and C72F handlers6/7 checked; inline data barriers retained.54 metacells do not imply64; semantics of headerbyte4 and high gridflags unresolved. Static structural claims remain separate from artificial actual fetch roots; no new runtime execution or natural reachability claims.

Representative ending/both transformations and broad gameplay already documented in scenarios.json/gameplay.md; saved experiments reused without unchanged replay. Connected paths and directcall frontiers reviewed; no missing concrete continuation within accepted batch. Further actor selectors and mixed bank content require redirect consumer/entry-contract research, not speculative linear decoding. This is ordinary easy-gain stopping, not terminal exhaustion.

Fresh final checkpoint maps/pass-002-complete.json and generated/pass-002-complete; analysis/pass-002-complete-verification.json confirms ok=true,byte_identical=true; ROM SHA unchanged3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc; map SHA73f66c6484b27d7d931f58772e1cfb94c739f2d638177be2b3fe4627df518703. Earlier pass-002-final checkpoint also retained before18-byte tail continuation. Internal state saved and map.validate passed. Commentary/source untouched, full current-source commentary and editorial audit remain pending.

Toolkit NES-001 unchanged; no new issues found. See analysis/toolkit-issues.md. No toolkit edits, publication, archive, cleanup or deletions. No live server.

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


## Round4 disassembly complete — incomplete ROM

ROM classification: 93.92% (246215 / 262160 bytes classified; 15945 bytes unknown).

Exactly one pass. Accepted 19536 unique new bytes: 957 Code and 18579 Data; 35 added regions. All 1202 prior classifications preserved exactly. R3-001..004 verified; prior histories retained. No new Observed/natural reachability claim.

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
| PRG 7 | 1414 | 4423 | 5837 | 2355 |
| PRG 8 | 994 | 6585 | 7579 | 613 |
| PRG 9 | 143 | 7087 | 7230 | 962 |
| PRG 10 | 1791 | 4879 | 6670 | 1522 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6563 | 8182 | 10 |
| PRG 13 | 536 | 7378 | 7914 | 278 |
| PRG 14 | 6825 | 327 | 7152 | 1040 |
| PRG 15 | 3036 | 5098 | 8134 | 58 |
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

Independent four-graph configured-binary reproduction, status/fixed-container reproduction, per-group contextual decoding, raw data checks and contract review are retained under analysis/round4/disassembly (review.md, data-review.json, inspected-decodes.json, new-regions.json). Exact complement 211 intervals in unknown-complement.json; classification.json includes perbank counts. Generic data leaves exact schemas and selector domains unresolved without retaining clear noncode as unknown. C9D5 restores prior bank; interior variants require initialized scratch; fixed null lower slots authorize fetch only; shared A40E..A410 preserved Code.

Saved analysis/state.json and maps/current.json; map.validate passed. Fresh maps/pass-004-complete.json equals current, SHA 5cf15ce32a61a77216242cec303cf9061a3ad12fcb71f753abbfbed9f8604252; generated/pass-004-complete rebuild verified byte_identical=true in analysis/pass-004-complete-verification.json. Input ROM unchanged. Existing commentary/source untouched. Full next commentary must preserve prior source, integrate additions and correct RenderTextStream $0A=coordinates, $0D=newline; editorial audit pending.

Existing later-game, ending, transformation and map progression evidence reused without unchanged replay. Connected continuations closed; mixed actor/control/data residuals need new local entries/consumers/bounds. Ordinary easy-gain handoff, not terminal exhaustion. Next full current-source commentary then redirect. NES-001 unchanged; no new toolkit issues found; see analysis/toolkit-issues.md. No live server/writers, toolkit edits, archive execution, cleanup/deletion or publication. Local assets/evidence retained.


## Round5 disassembly complete — incomplete ROM

ROM classification: 96.25% (252321 / 262160 bytes classified; 9839 bytes unknown).

Exactly one pass. Accepted 6106 unique new bytes: 4845 Code and 1261 Data; 144 added regions. All 1237 prior classifications preserved exactly. R4-001..003 verified; prior histories retained. No new Observed/natural reachability claim.

| Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1087 | 7074 | 8161 | 31 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 5889 | 243 | 6132 | 2060 |
| PRG 5 | 1980 | 2090 | 4070 | 4122 |
| PRG 6 | 6580 | 367 | 6947 | 1245 |
| PRG 7 | 2729 | 5114 | 7843 | 349 |
| PRG 8 | 1467 | 6666 | 8133 | 59 |
| PRG 9 | 155 | 7087 | 7242 | 950 |
| PRG 10 | 2605 | 5111 | 7716 | 476 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6563 | 8182 | 10 |
| PRG 13 | 720 | 7418 | 8138 | 54 |
| PRG 14 | 7322 | 395 | 7717 | 475 |
| PRG 15 | 3066 | 5118 | 8184 | 8 |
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

Independent eight-graph configured-binary reproduction and31 data interval checks, per-group contextual decoding, raw data checks and contract review are retained under analysis/round5/disassembly (review.md, data-review.json, inspected-decodes.json, new-regions.json). Exact complement 115 intervals in unknown-complement.json; classification.json includes perbank counts. Generic data leaves exact schemas and selector domains unresolved without retaining clear noncode as unknown. C9D5 restores prior bank; interior variants require initialized scratch; fixed null lower slots authorize fetch only; shared A40E..A410 preserved Code.

Saved analysis/state.json and maps/current.json; map.validate passed. Fresh maps/pass-005-complete.json equals current, SHA b12e3df7c119d2580e6773a6715c96962cb1b8e13ef8af9cb4d5abc51502075a; generated/pass-005-complete rebuild verified byte_identical=true in analysis/pass-005-complete-verification.json. Input ROM unchanged. Existing commentary/source untouched. Full next commentary must preserve prior source, integrate additions; editorial audit pending.

Existing later-game, ending, transformation and map progression evidence reused without unchanged replay. Connected continuations closed; mixed actor/control/data residuals need new local entries/consumers/bounds. Ordinary easy-gain handoff, not terminal exhaustion. Next full current-source commentary then redirect. NES-001 unchanged; no new toolkit issues found; see analysis/toolkit-issues.md. No live server/writers, toolkit edits, archive execution, cleanup/deletion or publication. Local assets/evidence retained.

Annotation evidence coverage: 1381/1381 classified regions have evidence; 1188 Code regions. Execution coverage unchanged: zero new observed fetches; this pass adds Static structural evidence only. Source SHA remains 5fb6614328f651352cf92be273f4983598fb5b92fda52734559f0b2d53fd2231. Prior full commentary is preserved; additions await separate full current-source review. Village A37D/A37E records use interleaved pointer words, correcting the redirect handoff's loose 'split lanes' wording without changing structural role or bounds.


## Round6 disassembly complete — incomplete ROM

ROM classification: 99.99% (262131 / 262160 bytes classified; 29 bytes unknown).

Exactly one pass. Accepted 9810 unique new bytes: 4763 Code and 5047 Data; 156 added regions. All prior classifications preserved except evidence-backed ten-byte Data-to-Code correction; original420-byte remainder retained. R5-001..004 verified; prior histories retained. Separate10-byte Data-to-Code correction adds no classified bytes. No new Observed/natural reachability claim.

| Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1087 | 7105 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 7699 | 488 | 8187 | 5 |
| PRG 5 | 2940 | 5249 | 8189 | 3 |
| PRG 6 | 7314 | 877 | 8191 | 1 |
| PRG 7 | 3058 | 5134 | 8192 | 0 |
| PRG 8 | 1479 | 6710 | 8189 | 3 |
| PRG 9 | 598 | 7594 | 8192 | 0 |
| PRG 10 | 2718 | 5466 | 8184 | 8 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6573 | 8192 | 0 |
| PRG 13 | 720 | 7472 | 8192 | 0 |
| PRG 14 | 7684 | 499 | 8183 | 9 |
| PRG 15 | 3076 | 5116 | 8192 | 0 |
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

Independent fifteen-graph configured-binary reproduction and87 data interval checks, per-group contextual decoding, raw data checks and contract review are retained under analysis/round6/disassembly (review.md, data-review.json, inspected-decodes.json, new-regions.json). Exact complement 9 intervals in unknown-complement.json; classification.json includes perbank counts. Generic data leaves exact schemas and selector domains unresolved without retaining clear noncode as unknown. C842/C86F restore prior bank, C8D8 restores2; D8CE requires existing ID; fixed null lower slots authorize fetch only; shared A40E..A410 preserved Code.

Saved analysis/state.json and maps/current.json; map.validate passed. Fresh maps/pass-006-complete.json equals current, SHA 5fe04609e750f15f022497be68466a202b15c20a3996e7b7acecbe4860869c4e; generated/pass-006-complete rebuild verified byte_identical=true in analysis/pass-006-complete-verification.json. Input ROM unchanged. Existing commentary/source untouched. Full next commentary must preserve prior source, integrate additions; editorial audit pending.

Existing later-game, ending, transformation and map progression evidence reused without unchanged replay. Connected continuations closed; mixed actor/control/data residuals need new local entries/consumers/bounds. Ordinary easy-gain handoff, not terminal exhaustion. Next full current-source commentary then redirect. NES-001 unchanged; no new toolkit issues found; see analysis/toolkit-issues.md. No live server/writers, toolkit edits, archive execution, cleanup/deletion or publication. Local assets/evidence retained.

## Round6 redirect attempt-006 READY
R6-001 proposes3 Static callback RTS bytes atB151/B179/D0FD, with corrected primary pointer-table premise and combined bounded consumer/family/endpoint/stack constraints. Map/state/source unchanged:262131classified,29unknown/9spans. All-accepted hypothetical26unknown/6spans. Independent residual methods and exact bank-aware ledger persisted; see analysis/redirect/attempt-006/handoff.md and methods.md. Next independent disassembly, full commentary, redirect; final editorial pending. Ordinary ready handoff, not terminal exhaustion. ExistingNES-001 unchanged; no new toolkit issues found.


## Round7 disassembly complete — ROM incomplete

ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

Exactly one pass; R6-001 verified,3 new Code bytes and3 regions, Static only. All1537 prior regions retained without alteration. No new execution/reachability claim. Independent review: analysis/round7/disassembly/review.md, table-review.json, inspected-decodes.json and producer-exact.json. Exact residual6-span complement and per-bank counts persisted.

| Bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1087 | 7105 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 7699 | 488 | 8187 | 5 |
| PRG 5 | 2942 | 5249 | 8191 | 1 |
| PRG 6 | 7315 | 877 | 8192 | 0 |
| PRG 7 | 3058 | 5134 | 8192 | 0 |
| PRG 8 | 1479 | 6710 | 8189 | 3 |
| PRG 9 | 598 | 7594 | 8192 | 0 |
| PRG 10 | 2718 | 5466 | 8184 | 8 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6573 | 8192 | 0 |
| PRG 13 | 720 | 7472 | 8192 | 0 |
| PRG 14 | 7684 | 499 | 8183 | 9 |
| PRG 15 | 3076 | 5116 | 8192 | 0 |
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

State saved/exported and map.validate passed. Fresh maps/pass-007-complete.json equals current; SHA 3611144acb0521c36a9022fb32ee25032213e6fef865d535685f7ed5826b30ca; analysis/pass-007-complete-verification.json confirms byte_identical=true. ROM and commentary source unchanged. Prior full commentary analysis/round6/commentary/handoff.md preserved. Full current-source commentary next, then redirect; editorial audit pending. Existing progression/ending evidence reused without replay. No forced residual classification. No new toolkit issues found; existing NES-001 retained in analysis/toolkit-issues.md. No live server/writers, toolkit edits, archive execution, cleanup/deletion or publication. Ordinary easy-gain handoff, not terminal exhaustion.


Round7 redirect attempt-007: R7-001 store-and-halt6bytes and R7-002 sound4 actor prefix5bytes READY after corrected-premise/independent-constraint review. No runtime replay or classification changes. Exact input, primary reasoning, residual alternatives and independent review recipes: analysis/redirect/attempt-007/handoff.md, methods.md, residual-review.md. Remaining26unknown accepted; hypothetical15 only.


## Round8 disassembly complete — ROM incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

Exactly one pass; R7-001 and R7-002 verified,11 new Static Code bytes/two regions. All1540 prior regions preserved verbatim; no execution/natural-entry, diagnostic meaning or deadness claim. Independent evidence: analysis/round8/disassembly/review.md, inspected-decodes.json and audio-consumer-exact.json. Exact residual complement physical AAF9+1,1002B+3,14018+8,1C84F+3. Code/data decisions remain materially ambiguous as localized in attempt007/residual-review.md; no forced orphan classification.

| Bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1087 | 7105 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 7704 | 488 | 8192 | 0 |
| PRG 5 | 2942 | 5249 | 8191 | 1 |
| PRG 6 | 7315 | 877 | 8192 | 0 |
| PRG 7 | 3058 | 5134 | 8192 | 0 |
| PRG 8 | 1479 | 6710 | 8189 | 3 |
| PRG 9 | 598 | 7594 | 8192 | 0 |
| PRG 10 | 2718 | 5466 | 8184 | 8 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6573 | 8192 | 0 |
| PRG 13 | 720 | 7472 | 8192 | 0 |
| PRG 14 | 7690 | 499 | 8189 | 3 |
| PRG 15 | 3076 | 5116 | 8192 | 0 |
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

State saved/exported and map.validate passed. Fresh maps/pass-008-complete.json equals current; SHA 4568997ecc752bd8d324802ccb9cb9cdf84bf8e807d41e7ba371ab511009ace5; analysis/pass-008-complete-verification.json confirms byte_identical=true. ROM/commentary source unchanged. Prior full-source commentary analysis/round7/commentary/handoff.md preserved; next full current-source commentary must integrate additions without prepare overwrite, then redirect. Editorial audit pending. Existing later-game/ending/transformation evidence reused without unchanged gameplay replay. Closed halt self-edge and accepted actor-tail continuation leave no uninspected connected child. Ordinary easy-gain handoff, not terminal exhaustion. No new toolkit issues found; existing NES-001 retained in analysis/toolkit-issues.md. No toolkit edits, archive execution, cleanup/deletion or publication; no live server/writers. Evidence local.
