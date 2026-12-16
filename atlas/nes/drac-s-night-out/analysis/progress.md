# Disassembly progress

## Current coordinator terminal status

Workflow reached justified terminal incomplete after round8 redirect primary
rejection review and final editorial acceptance. ROM classification: 99.99%
(262145 / 262160 bytes classified; 15 bytes unknown in four spans). No ready
leads; classification remains incomplete and resumable on changed evidence or a
justified new method. Final checkpoint pass-008-complete; current-source readability,
editorial audit and fresh byte-identical verification complete. See
analysis/terminal-handoff.md, analysis/coordinator-rejection-review.md and
analysis/final-editorial/handoff.md. Explicit document selection is in
archive-options.json with full accounting in analysis/archive-document-selection.json.
No archive execution, cleanup/deletion, publication or toolkit modification.
Historical phase records below are retained and superseded by this current status.

Workspace initialized. Baseline and classification have not run.

Round 1 disassembly in progress. Baseline established and byte-identically verified in analysis/baseline-verification.json. Current phase: disassembly; no prior state restored. Configured release binary retained. Local RPC evidence will be in analysis/round1.

Round 1 gameplay milestone: Correct NES controls require `emulator.input {port:1,buttons:[...]}` (full held set). Earlier `{button,pressed}` experiments were silently ignored; do not replay them. Preserve historical logs. Clean actual gameplay snapshot: analysis/round1/actual-start.snapshot.json. Natural route in progress-game.py uses left+down, right+down+A, left+down+A, right+down, left+down+B, right+down+A (180 frames each), then Select. Captures confirm castle traversal/stair descent and status transition. Artificial round2/round5: restore clean snapshot, clear controls, patch RAM $03C7=1/4 then $01C0=$81; 90 frames then right+A+B90, clear30. Distinct castle geometry confirmed. $82 is carriage transition, $83 village gameplay; $84 interior room, $85 alternate interior, $88 three-door bonus room, $89 license. Round5+$03C8=1+$01C0=$86 yields Game Over, not ending. All patches artificial; no natural reachability claim. Scripts include exact budgets, trace settings and releases. Persistent snapshots/captures remain local. Ending mechanism unresolved; bounded final room interaction test ongoing. Current annotation batch reviews 7,709 rooted instructions (15,802 bytes), zero conflicting instruction boundaries, with 748 bank-aware decode groups. Internal state saved at batch end; do not assume save before then. No deletion/publication/toolkit edit.

## Round 1 disassembly completed — incomplete ROM

ROM classification: 58.65% (153751 / 262160 bytes classified; 108409 bytes unknown).

Classification: Code17,086; generic/structured Data5,593; CHR Image131,072. All836 classified regions carry evidence; 264 unknown intervals remain. Physical union counted from internal state, no raw fallback counted. Exact complement: analysis/round1/unknown-complement.json.

| Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header  | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 0 | 0 | 8192 |
| PRG 1 | 0 | 533 | 533 | 7659 |
| PRG 2 | 0 | 0 | 0 | 8192 |
| PRG 3 | 0 | 214 | 214 | 7978 |
| PRG 4 | 1874 | 0 | 1874 | 6318 |
| PRG 5 | 550 | 442 | 992 | 7200 |
| PRG 6 | 2308 | 0 | 2308 | 5884 |
| PRG 7 | 406 | 152 | 558 | 7634 |
| PRG 8 | 538 | 0 | 538 | 7654 |
| PRG 9 | 143 | 743 | 886 | 7306 |
| PRG 10 | 1207 | 0 | 1207 | 6985 |
| PRG 11 | 0 | 105 | 105 | 8087 |
| PRG 12 | 1222 | 0 | 1222 | 6970 |
| PRG 13 | 536 | 2987 | 3523 | 4669 |
| PRG 14 | 5968 | 253 | 6221 | 1971 |
| PRG 15 | 2334 | 148 | 2482 | 5710 |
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

Execution separately: 5224 unique saved physical ROM instruction starts, 10784 contextual roots (mixed natural/artificial). This is not byte coverage and saved initial paging was partial. Detail drops intentional; aggregates zero dropped in completed summaries.

State saved analysis/state.json and portable maps/current.json. Final checkpoint maps/pass-001-final.json, generated/pass-001-final, analysis/pass-001-final-verification.json: map valid; ca65 rebuild byte-identical; unchanged ROM SHA-2563434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc. Earlier verified checkpoints baseline and pass-001 preserved. Final source readability/editorial phase not performed here.

Ending check: state4 shows bedroom, state5 shows distinct basement/interior; right/up+A/A/Start did not reach ending. State8 is three-door bonus, state9 license. Natural ending and transformation contracts deferred to redirect; no claim of complete gameplay. Single easy-gain disassembly pass stops after representative systems and bounded static direct-call closure (326 then15 then4 new entry contracts); precise next avenues in leads.json. Toolkit findings: one confirmed documentation bug, associated suspected validation defect under NES-001; no blocker. See analysis/toolkit-issues.md.

## Round 1 commentary — active
Prepared frozen commentary baseline from pass-001-final. Source readability review is active across all 836 classified regions (17,086 code bytes,5,593 data bytes,131,072 CHR bytes) and264 unknown spans. No handoff to redirect until source naming/comments, fresh verification and reading refresh complete. Scripts and coverage records in analysis/round1/commentary/.

## Round 1 commentary — completed current-source scope

Full source commentary covers all836 classified regions (812 code fragments,23 data/header/vector/descriptor regions,1 CHR image region) and264 unknown spans; all1,100 physical inventory entries preserved. Added1,318 physical control-flow labels,604 exact-value storage/hardware symbols,28 immediate controller/scene/object-field constants and94 meaningful algorithm units. Unresolved continuation game meanings remain explicit beside the code; no invented classifications or game meanings. Detailed result: commentary/progress.md; semantic limits: commentary/uncertainties.md; handoff: analysis/round1/commentary/handoff.md; coverage: analysis/round1/commentary/coverage.json.

Final fresh commentary/verification.json: ok=true,byte_identical=true, unchanged ROM SHA-2563434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc. commentary/reading-after.asm refreshed. maps/current.json equals maps/pass-001-final.json and analysis/state.json unchanged against frozen phase1-state.json. No source readability ranges deferred at the current mechanical/uncertainty standard. Whole-ROM classification58.65% remains separate; final editorial_audit pending. No redirect/audit/archive/cleanup/deletion/publication/toolkit edits. No live server. Toolkit issue NES-001 unchanged (confirmed documentation bug, suspected validation defect), bounded workaround, no blocker. Source/assets stay local.

## Round 1 redirect — active
Attempt analysis/redirect/attempt-001 follows lower-bank/village/castle record consumers and fixed-bank residual dispatch, with scene10 artificial milestone. Table evidence supports bounded map grids, split-pointer records and54 metacells; classification changes deferred to disassembly. Scene10 renders a full map (not ending), reaches bank0/1 code; retained snapshot/contexts and bounded recipe. Latest findings, failed-method scope and exact continuation frontier in attempt-001/progress.md. Current map/state/source unchanged; no toolkit edits or cleanup.

## Round1 redirect — complete with ready batch
R1-001/002/003 updated ready. Combined supported proposal maximum14417 previously unknown bytes (1994code,12423data), exact ranges/candidates in analysis/redirect/attempt-001/{data-proposals,code-proposals}.json; zero internal boundary/barrier/code-data conflicts. Village/castle/map-image structures, seven-handler fixed dispatcher, metacells, score/clock consumers inspected. Artificial ending congratulations and both transformations visited with source-derived prerequisites; scenarios/gameplay updated. Handoff analysis/redirect/attempt-001/handoff.md includes corrected failed proofs, bankcontext error rejection, observed/static distinction and avenue stopping reasons. Classification/map/state/source remain unchanged153751/262160; no archive/audit/cleanup/publication/toolkit edits. NES-001 unchanged; no new toolkit findings. Next phase disassembly independently reviews combined batch, preserving readable source and byte-identical gates.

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

Round2 commentary gate passed: analysis/round2/commentary/handoff.md. Redirect attempt-002 active against pass-002-complete; map/state/source frozen. Inspecting residual consumer contracts and exact unknown dispositions; no unchanged gameplay replay.

Round2 redirect attempt-002 complete with ready combined R2-001..004 batch:10349 code+48144 data=58493 maximum proposed bytes, independent review pending; no map/state/source changes. Current168186classified/93974unknown. Exact ledger/proposals, static bank contracts, no-overlap verification and caveats at analysis/redirect/attempt-002/handoff.md. Not terminal exhaustion; next round3 disassembly, then full commentary/redirect. No live server/writer or new toolkit issues.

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

## Round3 commentary active
Preserved entire prior commentary under analysis/round3/commentary/prior-commentary and prior-active before fresh preparation. Remaining scope: all 233 additions plus carried-dependency/full inventory checks; checkpoint.md tracks work.

## Round3 commentary complete

Full readability scope complete: all 1202 classified physical regions and 234 explained unknown spans, 1436 reviewed scaffold entries, 454 meaningful units. Prior 969 classified regions and 221 meaningful units carried by physical identity; all 133 code and 100 data additions integrated. Prior entire commentary retained in analysis/round3/commentary/prior-commentary and prior-active before fresh preparation.

Functional source now explains map category/window searches and OAM markers, castle motion/recovery/interaction and actor allocation/collisions, village four-direction state families and pickup/entrance handling, interior state setup, reset hardware/RAM, shift/add multiplication, locally banked record/nibble reads, tile animation allocation/release and clipped draw/attribute continuation. Useful prior names/prose retained. MapSearchRadius corrects the old misleading selector name; named marker/animation workspace and referenced data origins use exact-value aliases. Shared pointer/opcode bytes and null-lower-bank fetch limits are explicit.

Fresh verification.json byte_identical=true; reading-after.asm refreshed. coverage.json and consistency.json under analysis/round3/commentary record inventory/identity/anchor checks. No pending readability ranges. Editorial audit remains pending for terminal acceptance; no audit/archive operation run. Map/state unchanged; source/assets/evidence remain local.

Unresolved game identities/flags are explained mechanically and retained in uncertainties.md. ROM classification remains incomplete at 226679/262160 (35481 unknown). Redirect must use the exact current complement and local bank/consumer contracts without unchanged broad gameplay replay. Toolkit NES-001 unchanged; no new toolkit issues found.

Handoff: analysis/round3/commentary/handoff.md.


## Round3 redirect complete — ready combined batch

R3-001..004 ready; attempt-003/handoff.md and exactproposals/234spanledger saved. Currentclassification226679/262160,35481unknownunchanged. Proposedmaximum19536unique=957code+18579data, hypotheticalresidual15945. Status167textstreams, audio15commandhandlers/pools, fixed35object+5/50spritecontainers, village/tilemetadata, interiorconstructors and fixed12streamhandlers investigated together. ROM/map/state/sourceunchanged; commentarybyteidentical=true. No terminalexhaustionclaim, no newtoolkitissues. Nextindependentdisassembly then fullcurrent-sourcecommentary/redirect.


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

## Round4 commentary complete; redirect active
Current-source readability gate complete1237regions/1075code/all211unknown; fresh byte-identical verification and reading refresh saved. Redirect attempt004 active from pass-004-complete; exact residual15945bytes/211spans. See analysis/redirect/attempt-004/progress.md. No map/state/source edits.

Round4 redirect milestone: accepted-call return-contract method produced connected interior/village/room graphs plus independent castle/status/bonus/map/fixed candidates. Primary bank contracts and current audit/data frontier saved analysis/redirect/attempt-004/progress.md. Research remains active; map/state/source unchanged.

## Round4 redirect complete — ready combined batch
R4-001..003 ready:6106unique proposed bytes=4845Code+1261Data; exact candidates/211interval dispositions in analysis/redirect/attempt-004. Current map/state/source unchanged(pass-004-complete);15945unknown/211spans. Hypothetical9839/115if all accepted. Connected interior/village/room and independent castle/status/bonus/map/fixed consumer/return contracts investigated. See handoff.md for method, evidence and actual deferred alternatives. Independent disassembly then full commentary; no terminal exhaustion claim. No new toolkit issues; NES-001unchanged.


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

Round5 commentary gate passed: full current-source readability, fresh byte-identical verification. Round5 redirect active in analysis/redirect/attempt-005; exact input 252321 classified / 9839 unknown / 115 spans.

Round5 redirect complete, combined ready batch analysis/redirect/attempt-005/handoff.md. R5-001..004 ready;9810unique proposed unknown bytes(4763Code+5047Data), hypothetical29unknown/9spans. Separate10-byte Data->Code correction1ED08..1ED12 fixes localized earlier generic-data overreach; R3-004 history appended. Current accepted252321classified/9839unknown/115spans and pass-005map/state/source/ROM unchanged. Full current-source commentary gate passed; final editorial audit pending. No new toolkit issues; NES-001 unchanged. No live server/writer, toolkit edits, cleanup/deletion, archive execution or publication. Next independent disassembly review, full commentary and redirect; not terminal exhaustion.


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

## Round6 commentary gate and redirect active
Full current-source commentary handoff accepted as input:1537 regions,1257 code fragments,773 meaningful units,1546 scaffold entries; fresh verification/read refresh complete. Redirect attempt-006 active; exact29-byte/nine-span residual retained. First frontier: primary-evidence structural rejection review, with narrower/header-contract alternatives. Final editorial audit pending.

Round6 redirect attempt-006 milestone: corrected primary table-reference premise for B151/B179 and separated village zero-dispatch reachability gate from bounded callback structural role. Three one-byte Static RTS callback proposals; map/state/source unchanged. Primary artifacts and combined-constraint reasoning in attempt-006/methods.md, collision-table.json, contracts-decodes.json and primary-residuals.json. Independent headers, skipped sound prefix, carry suffix and fixed thunks inspected; exact ledger/combined handoff being packaged.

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


## Round7 redirect attempt-007 active
Full current-source commentary gate passed (1540 regions/776 units; final editorial pending). Research-only primary rejection review from pass-007-complete SHA3611144acb0521c36a9022fb32ee25032213e6fef865d535685f7ed5826b30ca;26 unknown bytes/six spans. Changed-method frontier: independently assess split header null-vector versus zero-field claims and complete local module contracts; preserve attempt-006 evidence and no unchanged runtime replay.

Round7 redirect attempt-007 substantive milestone: combined complete self-origin store-and-halt contract with independent bounds (R7-001,6bytes) and established sound4/interface/actor-family/shared-tail clobber contract (R7-002,5bytes). Changed premises and primary artifacts preserved in methods.md, primary-review.json, source-excerpts.txt and sound-prefix-peers.json.

## Round7 redirect attempt-007 READY
Two Static Code proposals total11bytes; current accepted classification unchanged262134/262160,26unknown/sixspans; hypothetical15unknown/fourspans. All remaining header/CLC/reset claims received localized primary rejection review, including six null-JMP versus two zero-byte split. Exact fresh map complement and identities persisted. See analysis/redirect/attempt-007/handoff.md and methods.md. Next independent disassembly, full commentary, redirect; final editorial pending. No new toolkit issues found; existingNES-001 retained. No map/state/source/ROM edits, live server/writer, toolkit changes, archive execution, cleanup/deletion or publication.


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

## Round8 commentary gate / redirect active

Current-source readability complete per analysis/round8/commentary/handoff.md; final editorial audit pending. Redirect attempt008 active from pass-008-complete,15unknownbytes/fourspans. Primary residual reasoning review; research only. Frontier and identities:analysis/redirect/attempt-008/.

Round8 redirect primary review checkpoint: attempt008/handoff.md and rejection-review.md record no ready leads/proposed0/accepted0, exact15bytes/fourspans. Fresh immutable bytes/neighbors, source excerpts and targeted family searches did not resolve code/data alternatives. Tentative incomplete requires coordinator primary review; corrected inference/test resumes redirect directly. Map/state/ROM/source unchanged; current commentary gate complete and final editorial audit pending. No new toolkit findings; existingNES-001 preserved. No unchanged gameplay replay or server/writer.

Coordinator inspected attempt008 primary rejection reasoning/artifacts and accepted terminal incomplete on unchanged premises; no revised concrete method identified. Empty-pass status finalized incomplete; exact15unknownbytes and pending final editorial gate preserved.
