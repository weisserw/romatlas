# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator round 1 — disassembly (in progress)
Input: initialized workspace, empty leads and no classification checkpoint.
Verified baseline: maps/baseline.json; generated/baseline; analysis/baseline-verification.json (byte_identical=true).
Mapper 66 runtime unsupported: emulator.start returns explicit unsupported mapper error; see analysis/disassembly/round-001/emulator.start.json. Static decoding/discovery with explicit effective contexts remains available. Reviewed vector-rooted static candidates and bounded startup expansion in analysis/disassembly/round-001; classification/checkpoint in preparation. Runtime progression cannot run with configured binary; no alternate binary or ROM patch used.

## Coordinator round 1 — disassembly output

ROM classification: 21.78% (35680 / 163856 bytes classified; 128176 bytes unknown).

Incomplete phase, nonterminal. Input: empty classifications/leads; verified baseline established once. Output: analysis/state.json, maps/current.json, exact checkpoint maps/pass-001-connected.json, generated/pass-001-connected, analysis/pass-001-connected-verification.json (byte_identical=true; map SHA-256 3737ba6730484f4d1acb9c8a743f86b235ff5a42369ce6e33b238b6c01755fa2). Validation passed; ROM identity unchanged. 58 regions, all have structural evidence; 1122 code bytes, 32768 CHR image bytes, 1790 other data bytes. Execution coverage unavailable/zero observed fetches; no natural reachability claimed. Current-source commentary remains for the next phase.

Handoff: [round-001/HANDOFF.md](disassembly/round-001/HANDOFF.md). Unknown complement/counts and RPC evidence are linked there. No incoming leads; bounded startup and bank1 display-clear route verified statically. Three concrete new redirect leads ready: R1-BANK1-Y10, R1-BANK3-Y4, R1-NMI-DISPATCH. Further banked consumers/stack contracts require redirect investigation; not terminal exhaustion.

Toolkit report: [toolkit-issues.md](toolkit-issues.md), NES-001 (one documented missing feature, mapper66 runtime; runtime work blocked, static work possible; no confirmed/suspected bugs). All progression/shortcut milestones unavailable; scenarios.json records failure. Earlier empty pass-001 checkpoint is retained as superseded fidelity-only history; pass-001-classified is also superseded by connected.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 658 | 12 | 7522 |
| PRG 01 | 0 | 0 | 8192 |
| PRG 02 | 0 | 0 | 8192 |
| PRG 03 | 88 | 206 | 7898 |
| PRG 04 | 100 | 0 | 8092 |
| PRG 05 | 0 | 0 | 8192 |
| PRG 06 | 0 | 0 | 8192 |
| PRG 07 | 92 | 225 | 7875 |
| PRG 08 | 0 | 0 | 8192 |
| PRG 09 | 0 | 0 | 8192 |
| PRG 10 | 0 | 0 | 8192 |
| PRG 11 | 92 | 22 | 8078 |
| PRG 12 | 0 | 0 | 8192 |
| PRG 13 | 0 | 138 | 8054 |
| PRG 14 | 0 | 0 | 8192 |
| PRG 15 | 92 | 1171 | 6929 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |

## Coordinator round 1 — commentary output

Current-source readability complete on unchanged pass-001-connected baseline. All 58 classified regions (1122 code, 1790 data, 32768 CHR bytes) reviewed and all 24 unknown intervals (128176 bytes) locally explained. commentary/source/game.asm now names routines/branches, known RAM and hardware operands and table consumers, with concise explanations of startup, NMI/DMA, object clearing, palette/scroll, name-table filling, replicated reset/bank writes and stack-return convention. Unresolved game meanings remain explicit; no map/classification changes.

Review: commentary/review.json, 82 reviewed interval records plus compact classified units. Full current-source readability has no pending gaps; final editorial_audit remains pending and no final audit ran. Fresh final commentary/verification.json: byte_identical=true; source/game.asm SHA-256 751491da181d3260196d69a99554f8c6627ba54a50683480e14cfa5e9b639abc. commentary/reading-after.asm refreshed. Frozen before/ and baseline retained; ROM identity unchanged. All artifacts stay local.

Compact handoff: analysis/commentary/round-001/HANDOFF.md. Research avenues R1-BANK1-Y10, R1-BANK3-Y4 and R1-NMI-DISPATCH remain for redirect; no terminal exhaustion asserted. Toolkit report unchanged: NES-001 documented mapper66 runtime missing feature, no confirmed/suspected bugs. Disk 28 GiB available; no deletion, archive or publication.

## Round 1 — redirect active checkpoint

Static connected investigation in analysis/redirect/round-001-static-continuations/; exact live frontier in FRONTIER.md. All three original avenues investigated beyond entry: bank1 initializer and page2 continuations, bank3 four-byte record consumer and startup records, NMI selector5 ($80BA) through actor dispatch and 32 candidate handlers plus nested dispatch targets. Latest bounded graph: 1861 nodes/3972 bytes including accepted baseline; these are research candidates, not classified bytes. Inline data at $9152 excluded via immediate-LDA/BEQ proof. Exact bank contexts retained in walk-decodes.json. Input map/ROM/source/state unchanged. Work continues in redirect on concrete streams, record IDs, pending bank calls and table bounds; no terminal claim.

## Round 1 — redirect combined ready handoff

All three original bank/NMI avenues investigated with connected continuations and concrete independent tables/containers. New lead R1-CONNECTED-BATCH proposes16497 unique bytes (9087 Code,7410 Data) in100 physical ranges, including31 actor handlers, stage handlers, audio streams, PPU/background columns and sprite containers. Zero final code/data conflicts. This is proposed evidence only; map remains35680 classified/128176 unknown. Exact unknown complement reused with contexts/neighbors/proposal dispositions. Corrected interim32 actor-word count to31 at independent code boundary$8F3E; corrected mixed stage pointer run by separating128 stage words at$E9B4 from69 background pointers at$EAB4 and preserving rejected whole-run decoding.69/69 background streams terminate within consumer bounds. Sound FF terminators consumeone byte; sprite$D2D2 cell has no target claim. GenericData used where non-code is clear without full schemas.

Durable handoff: analysis/redirect/round-001-static-continuations/HANDOFF.md; primary RPC decodes, node graph, per-instruction/data proposals, parser evidence, summary and unknown-ledger alongside. analysis/leads.json preserves history and records all updates. Runtime mapper66 unavailable, no observed/natural-reachability claim; no unchanged runtime replay. No ROM/map/state/source/toolkit edits, publication/archive/deletion/commit. Not terminal exhaustion: next independent disassembly, then full commentary and redirect.

## Coordinator round 2 — disassembly active review
Input: maps/pass-001-connected.json; R1-CONNECTED-BATCH. Independently fresh-decoded all4218 candidate instructions in83 groups (9087bytes) with configured binary; all match exact boundaries/context. Consumer/pattern checks support7410Data bytes; zero overlaps. Primary review evidence saved in analysis/disassembly/round-002. Code-only execution-view API rejected initial data annotation before map.save; correcting data views. Incidental pass-002-connected checkpoint of unchanged old current map is superseded fidelity-only history; final reviewed checkpoint will use pass-002-reviewed. No classifications counted before save.

## Coordinator round 2 — disassembly output

ROM classification: 31.84% (52177 / 163856 bytes classified; 111679 bytes unknown).

Incomplete, nonterminal. Input pass-001-connected (35680classified/128176unknown) and R1-CONNECTED-BATCH; independently accepted all16497 proposed unique bytes (9087Code+7410Data) in100 merged unknown ranges. Output analysis/state.json, maps/current.json, maps/pass-002-reviewed.json, generated/pass-002-reviewed and analysis/pass-002-reviewed-verification.json. Byte-identical rebuild and map validation passed. Map SHA256 105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32. Total200 regions:10209Code,9200Data,32768Image. All Static; runtime fetch coverage unavailable and natural reachability unresolved.

Lead R1-CONNECTED-BATCH verified; prior three research IDs retain history. No rejected subsets of the corrected final batch; historical mixed-pointer roots, type31 frame inference and $9152 fallthrough remain excluded. Structural review covers bank-return contracts, actor31 boundary, forced branch, full ASL stage capacity, PPU/audio/background consumers and generic sprite/envelope data. REVIEW.md records exact evidence and limits; fresh-decodes.json independently verifies all4218 candidate instructions. Remaining selector/layout questions go to redirect after commentary; no global exhaustion claim.

Toolkit report: [toolkit-issues.md](toolkit-issues.md), NES-001 documented mapper66 runtime missing feature; no new toolkit issues. Runtime/scenarios unchanged and unavailable; no repeat. Initial Data execution-view rejection was corrected API usage before saved map changed. Incidental pass-002-connected retains unchanged baseline and is superseded fidelity-only history. Existing commentary untouched for next phase. ROM identity unchanged; no toolkit edits, publication/archive/deletion/commit.

| Physical bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3597 | 118 | 3715 | 4477 |
| PRG 01 | 70 | 0 | 70 | 8122 |
| PRG 02 | 0 | 0 | 0 | 8192 |
| PRG 03 | 155 | 206 | 361 | 7831 |
| PRG 04 | 109 | 0 | 109 | 8083 |
| PRG 05 | 0 | 0 | 0 | 8192 |
| PRG 06 | 0 | 0 | 0 | 8192 |
| PRG 07 | 179 | 491 | 670 | 7522 |
| PRG 08 | 402 | 1725 | 2127 | 6065 |
| PRG 09 | 0 | 2697 | 2697 | 5495 |
| PRG 10 | 1736 | 84 | 1820 | 6372 |
| PRG 11 | 2364 | 416 | 2780 | 5412 |
| PRG 12 | 1400 | 1193 | 2593 | 5599 |
| PRG 13 | 105 | 1083 | 1188 | 7004 |
| PRG 14 | 0 | 0 | 0 | 8192 |
| PRG 15 | 92 | 1171 | 1263 | 6929 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Compact handoff: analysis/disassembly/round-002/HANDOFF.md; counts.json and unknown.json preserve exact internal-map complement.

## Round2 commentary completed

All currently classified source is readable on pass-002-reviewed; 305 full-ROM scaffold intervals and 264 meaningful units reviewed, including 111679 unknown bytes with preservation notes. Entire prior commentary preserved at analysis/round-2/commentary. Reused 58 exact classified physical intervals and refreshed affected dependency claims; named/commented all new actor/stage/audio/sprite/background/PPU/controller source. No remaining commentary frontier. Compact handoff: analysis/commentary/round-002/HANDOFF.md; scope/review there and current commentary/progress.md explain coverage and uncertainty.

Fresh final configured-toolkit verification byte_identical=true; reading-after.asm refreshed. Source SHA256 49145b78b2cdc8c509b7057d309f0133fa082fc49126aea172e19ae48f33b8a8. ROM/map/state unchanged. Classification still 52177/163856 bytes (31.84%), unknown111679; readability does not establish classification or final acceptance. editorial_audit pending, no audit. NES-001 unchanged; no toolkit edits, sharing/archive/delete/commit/runtime experiment.

## Round2 redirect active

Input pass-002-reviewed (SHA105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32), 52177classified/111679unknown. Current source readability complete. Unique research attempt analysis/redirect/round-002-structural-contracts; FRONTIER.md tracks static pending-call/consumer and non-code boundary alternatives. Reusing prior evidence and mapper66 rejection; no unchanged runtime retry. ROM/map/state/source/toolkit unchanged; no terminal assessment yet.

## Round2 redirect structural/return review checkpoint

Connected static research completed finite NMI/bank/state/type/script dispatch families, full sound-record container, stage objects/parameters, graphics/tile/text sources and small consumed arrays. Local18-byte baseline envelope contradiction isolated at page3$9419..$942A. Return-path audit exposed impossible early-loop witnesses and local failure-memo bookkeeping; both corrected without toolkit/map/source mutation. Independent structural review of67 withdrawn code units now separates intended routine role/bounds/context from predecessor reachability. Evidence in analysis/redirect/round-002-structural-contracts/structural-review.md and FRONTIER.md; final graph/proposal/lead packaging underway, not terminal exhaustion.

## Round2 redirect — combined ready handoff

Lead R2-STRUCTURAL-BATCH proposes111674 new unique bytes (35237Code+76437Data) plus18 existing envelope bytes reclassified toCode.0 bytes accepted/annotated in redirect; map/state remain52177classified/111679unknown on pass-002-reviewed SHA105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32.384 exact merged proposal ranges;21322 structural instruction nodes/45464bytes including accepted baseline, zero conflicts. Independent role/entry contracts, primary configured decodes, finite tables/records and generic data inspections support the full batch; conditional return/reachability remains separate. Impossible witness choices and intermediate withdrawals retained; all67 independently supported structural units reviewed under own contracts, zero baseline withdrawals.18-byte correction is page3$9419..$942A, not a new-byte gain.

If all independently accepted,5 bytes remainUnknown in4 intervals (B84D2, page1 85E4one, page2 CF31one/E7E5one). Exact current105-interval unknown complement, projected residuals and compact ambiguity review saved. R2-RESIDUAL-FIVE is blocked, not ready for unchanged replay. HANDOFF.md in analysis/redirect/round-002-structural-contracts is authoritative; no live research process/frontier remains. Next independent disassembly, byte verification, full new-source commentary and redirect. Not terminal exhaustion/archive/editorial acceptance.

ROM/source/map/state/configured binary identities preserved (integrity.json); source SHA49145b78b2cdc8c509b7057d309f0133fa082fc49126aea172e19ae48f33b8a8. AllStatic; mapper66 runtime remains unavailable, no unchanged startup/gameplay retries or observed/natural/compatibility claims. No toolkit edit, commit, publication, archive or deletion. Disk28GiB free; cited durable evidence retained locally.

## Round3 disassembly active

Reviewing R2-STRUCTURAL-BATCH from pass-002-reviewed; role/entry/bank/stack and data-boundary review in analysis/disassembly/round-003/FRONTIER.md. No new bytes accepted yet.

## Round3 disassembly output

ROM classification: 100.00% (163851 / 163856 bytes classified; 5 bytes unknown).

Incomplete: rounded100.00% does not establish completion; five bytes remain materially ambiguous in four intervals. Accepted R2-STRUCTURAL-BATCH in full:111674 new bytes (35237Code+76437Data),384 merged unknown ranges, plus18 existing Data bytes corrected toCode at page3$9419..$942A after splitting old envelope prefix. Total585regions: 45464Code, 85619Data, 32768Image. All classified regions retain structural evidence and Static provenance.

Input pass-002-reviewed SHA105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32. Output analysis/state.json, maps/current.json, maps/pass-003-reviewed.json SHA5bce75f2ccd9d40874b60908a42454b3d0199aae21694d728893fbd0fa16ea47, generated/pass-003-reviewed. analysis/pass-003-reviewed-verification.json confirms byte_identical=true; map validation passed. Independent review: analysis/disassembly/round-003/REVIEW.md, review-summary.json, fresh-decodes.json (16562candidate+6correction instructions in179groups), annotation-rpc.json and integrity.json.293pattern chunks and exact small/record/stream/frame backing checked; zero conflicts. Role evidence includes finite dispatch and field/consumer protocols, all67 own-entry structural groups and explicit stack/bank contracts; decoding alone was not acceptance proof. FDD0 nonlocal fourPLA/RTS accepted on stack effect plus adjacent four-operation/five-byte helper grammar, not an actual caller claim.

Lead R2-STRUCTURAL-BATCH verified. R2-RESIDUAL-FIVE remains blocked for unchanged retries: physical14429(2),34292,85825,92149. Exact counts/complement in counts.json and unknown.json; residual review reused and independently checked consistently against FDD0. No forced generic-data classification of trivial isolated returns; neither missing caller nor absence of execution proves Data. Next separate phase: full new-source commentary, then redirect. Existing commentary source/history unchanged and current-source readability for the newly classified batch is pending; final editorial audit not run.

Execution coverage unavailable/zero observed instruction fetches; natural reachability remains unresolved. NES-001 remains the existing documented missing feature (mapper66 runtime), no new confirmed/suspected bugs or missing features; see [toolkit-issues.md](toolkit-issues.md). Runtime scenarios/progression unchanged and unavailable, no unchanged retry. ROM/configured binary/source unchanged; no toolkit edits, sharing/archive/deletion/commit. Disk27GiB free; cited evidence retained.

| Physical bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7072 | 1120 | 8192 | 0 |
| PRG 01 | 6451 | 1739 | 8190 | 2 |
| PRG 02 | 6808 | 1384 | 8192 | 0 |
| PRG 03 | 6736 | 1456 | 8192 | 0 |
| PRG 04 | 3434 | 4757 | 8191 | 1 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 179 | 8013 | 8192 | 0 |
| PRG 08 | 2367 | 5825 | 8192 | 0 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 1736 | 6455 | 8191 | 1 |
| PRG 11 | 2444 | 5747 | 8191 | 1 |
| PRG 12 | 2631 | 5561 | 8192 | 0 |
| PRG 13 | 1596 | 6596 | 8192 | 0 |
| PRG 14 | 0 | 8192 | 8192 | 0 |
| PRG 15 | 4010 | 4182 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Compact handoff: analysis/disassembly/round-003/HANDOFF.md.

## Round3 commentary active

Input pass-003-reviewed SHA5bce75f2ccd9d40874b60908a42454b3d0199aae21694d728893fbd0fa16ea47; 163851/163856 classified, 5 unknown (incomplete). Entire prior commentary copied to analysis/round-3/commentary before fresh preparation. Full current-source readability pending: 45464Code,85619Data,32768CHR; carry prior names/prose/review by physical ranges and reverify changed dependencies. Durable frontier analysis/commentary/round-003/FRONTIER.md. No final audit.

## Coordinator resumed round3 commentary

Separate phase worker `round3_commentary` resumed the existing prepared pass-003 baseline, verified against current map, rather than regenerating over carried source. Its durable frontier now distinguishes 199 carried classified intervals / 264 units from 179 pending Code, 207 pending Data and four Unknown intervals. Current-source readability is still in progress; redirect and terminal acceptance must wait.

Inspected `/root/romatlas/scripts/archive.py` FINAL and document-selection logic. `archive-options.json` selects additional durable handoffs/reviews/frontiers/history and explicitly omits only redundant historical AGENTS/prompt/workflow copies. All currently unrecognized analysis/commentary Markdown accounted for; refresh after new phase documents. No archive execution, cleanup, deletion, toolkit edits or publication.

## Round3 commentary first group checkpoint

207 new Data intervals,32 new Code intervals and4 Unknown preservation notes reviewed; all280 Data + CHR reviewed,157 Code reviewed,147 Code pending. Added106 page-zero entry explanations and contextual transient/PPU/dispatch symbols; corrected known stale dependency/envelope claims. Fresh byte-identical verify passed; source SHAeba5063be49b3acb6203c41adb4e0228bcc4fb1e663fbc73519122166de97816. Full readability remains active and incomplete. Exact remaining physical ranges/bank contexts: analysis/commentary/round-003/pending-inventory.json; FRONTIER.md and commentary/progress.md describe completed systems and resume order. No redirect/audit/archive or toolkit edits.

## Round3 commentary second group checkpoint

Fourteen further Code intervals reviewed (171 reviewed/133 pending);92 additional functional notes across page-zero stage exits and transient contact/type-action effects. Fresh byte-identical configured verification passed, source SHA0d3d473c3ade356f622fff0ca6d0a6b8ae5f896b7a454bab85c275e0e0e8e011. Exact pending ranges refreshed at analysis/commentary/round-003/pending-inventory.json; FRONTIER describes next draft group and remaining systems. Commentary remains active/incomplete; no redirect or final audit.

## Round3 commentary third/fourth group verified rollover checkpoint

Twenty-one additional Code intervals reviewed (now192 reviewed/112 pending,23579 pending Code bytes). Added157 functional entry descriptions across transient behavior/contact/pose/timers/retirement and first four16-byte scene-script object families; scoped reused record fields and actual source/unit locations refreshed. All280Data/CHR and4Unknown preservation intervals reviewed. Current source SHA247d4cb69de7f2413b0848057f38ea8b818428007045b214e7212b691dc11b1f; fresh configured verify byte_identical=true and reading-after.asm refreshed. ROM/map/state/frozen baseline unchanged. Exact pending ranges in analysis/commentary/round-003/pending-inventory.json; resume page-zeroC8CC physical18652..19663. Full readability remains incomplete; same-phase context rollover required, no successful handoff/redirect/audit/archive.

## Round3 commentary fifth group — context interruption, not completion

Three further Code intervals reviewed through the fifth/sixth page-zero16-byte scene-object families. Now195/304Code intervals reviewed;109pending,21762bytes (page0:48/9752,page1:6/3325,page2:17/2045,page3:38/6640). All280Data/CHR and4Unknown notes reviewed. Corrected scene-record axes using FAEF and FC6D:0502=Y,0503=X; updated symbols/prose/units and related bounds/contact offsets. See analysis/commentary/round-003/scene-axis-correction.md.

Fresh byte-identical verify passed after correction; source SHAa55c163d43dbd1a27ed1077216a30be21affaf7913eb3088b25704c9f356a989, reading-after.asm refreshed, input/map/state identities unchanged in integrity-rollover.json. Exact remaining frontier in pending-inventory.json; next page-zeroD1AF physical20927..20988 andD1FA21002..21346. FRONTIER.md and RESUME.md require same-phase continuation; no successful phase handoff or redirect/audit/archive. NES-001 unchanged, no toolkit edits or new confirmed bug.

## Coordinator same-phase continuation

Round3 commentary worker ended explicitly interrupted with109Code intervals/21762bytes pending. Coordinator inspected RESUME/FRONTIER, current verification and scene-axis correction; resumed the same worker from page0D1AF physical20927 without a new baseline or phase transition. Full readability remains pending. Added RESUME.md and scene-axis-correction.md to explicit archive document preservation. No competing phase writer, redirect or terminal claim.

## Round3 commentary sixth coherent group verified

Continued same source/baseline; reviewed8Code intervals for seventh scene family and moving-support/attachment group with three companion records. Added44functional entries;203Code reviewed/101pending (20041bytes). Corrected scene axes preserved. Fresh configured byte-identical verify passed; source SHAb92ace49e6ae7f0c83ff74524b44a0c311275d7097600cbbd90b45aaac9d62cf. Exact pending inventory refreshed; next page-zeroD96D physical22909..23615. Same phase active, no successful handoff/redirect/audit.

## Round3 commentary seventh coherent group verified

Reviewed14Code intervals,74meaningful entries for ninth-through-twelfth scene groups, extending/returning companions and split-display source/copy helpers. Corrected four concrete prior contact-helper descriptions and explained paired timer decrement mechanics.217Code reviewed/87pending,17008bytes; exact pending inventory current, next page-zeroE853 physical26723..26778. Fresh byte-identical verification passed, source SHA89b79251c74dec303166bcc81ea0d8e3efa70d8cbd53df0a760086e2e24d737e. Same phase active; no redirect/final audit.

## Round3 commentary eighth coherent group verified

Reviewed21Code intervals,101functional entries across remaining page-zero scene operations, pickups/supports/material triggers, burst effects and script initialization.238Code reviewed/66pending,13849bytes; page0 has only5shared-helper intervals/1839bytes left. Group8 byte-identical verification passed (91b9bad…); a subsequent mechanical orbit alias rename awaits the next coherent verify. Source preserves local non-stored subtraction atEB7C; Q3-ORBIT-RETRACTION recorded for later redirect. No classification change or current-phase switch.

## Round3 commentary ninth coherent group — page zero complete

Five shared-helper intervals/95functional entries reviewed: recurring script dispatch, cell/material and PPU/glyph uploads, contact geometry/negative-side bias, actor spawning, rendering cancellation, nonlocal stack helpers and palette/event work. All current page-zero source now readable.243Code reviewed/61pending,12010bytes (page1:6/3325,page2:17/2045,page3:38/6640). Fresh configured verify byte_identical=true, source SHA4c75e058efdb9d36f285bacffe9b99891cc51ce889805214d9ed58d480813572; reading copy refreshed. Pending inventory/frontier current; continue page-one8000/80A7. Same-phase incomplete, no redirect/final audit.

## Round3 commentary tenth coherent group — page one complete

Reviewed all6remaining page-one Code intervals/83meaningful entries across map initialization/decompression/metatile and attribute queues, reference/camera fixed-point movement, material shape dispatch/nonlocal returns and five-slot transient physics. Explained shared RAM overlap and three newly understood table roles.249Code reviewed/55pending,8685bytes (page2:17/2045,page3:38/6640). Fresh configured byte-identical verify passed, source SHAb89e2e6dfa806b3445ffa2ce21b83aebf562729b14322b2c9fc905c781754da4. Exact inventory/frontier current; continue page-two8003 physical65555..65564. Same phase incomplete.

## Round3 commentary eleventh coherent group — page two complete

Reviewed17Code intervals/78meaningful entries for patch/fade/palette consumers, transient lists, all finite map-exit/saved-scroll/preset families and descriptor/background tails. Three source-table blocks now carry specific parallel-field descriptions.266Code reviewed/38pending,6640bytes, all in page three. Initial rebuild caught two RAM/ROM alias collisions; disambiguation restored byte-identical source. Fresh configured verify passed, source SHA5d8d027a9317ab9741af699acd02fdede41cc8f01835aca24c6021252e359dfa, reading copy refreshed. Exact pending inventory/frontier current. Same phase incomplete; continue page-three entry/status/graphics consumers.

## Round3 commentary twelfth coherent group verified

Reviewed20page-three Code intervals/85meaningful entries: score and decimal/status consumers, deterministic random/reset helpers, scene-screen loading and reference/contact/base-marker plus sorted transient frame composition.286Code reviewed/18pending,3918bytes, all controlled-reference state/material/physics/layout consumers already read. Fresh configured byte-identical verify passed, source SHAb5ca07607280c38ccad46fd8cebc525be9f646d56d73a299d74a1ff95b2a3d54. Exact pending inventory/main frontier current. Same phase incomplete; next E187 physical123287..123463.

## Round3 commentary completed

Full current-source readability complete:589scaffold intervals,1513meaningful units,304Code/280Data/CHR/fourUnknown explanations reviewed; zero pending ranges. Reused199exact prior classified intervals/264units, added1042functional entry explanations and207data records. Covered all current source with concrete corrected dependencies and mechanical uncertainty rather than invented original meanings. Scope and compact handoff: analysis/commentary/round-003/{SCOPE,HANDOFF}.md, scope-summary.json.

Final fresh configured verification byte_identical=true; reading copy refreshed. Source SHA81882bd610a4957489c1b839f5006a185c9723994021c64475cd9c79eb504902. ROM/map/state/frozen baseline unchanged in integrity-final.json; final-verification.json preserves the result. Classification remains100.00% rounded (163851/163856), fiveUnknown at14429(2),34292,85825,92149; incomplete. Q3-ORBIT-RETRACTION recorded for later redirect. Source corrections include scene axes, packed-envelope boundary,002Fcooldown versus002Ecounter, contact-helper/flag/stack/carry mechanics and RAM overlap. NES-001 remains the existing runtime missing feature; no new toolkit defect or edits. No redirect/final audit/archive/cleanup/delete/publication. Final editorial audit remains pending.

## Round3 commentary source-location metadata gate repaired

Tool contracts resolve references relative to commentary/source. Normalized all2102 region/unit references from source/game.asm:line to game.asm:line, refreshed actual targets and corrected checkpoint.py output. Every referenced file/line validated;589regions/1513units remain reviewed with zero pending. Source SHA81882bd610a4957489c1b839f5006a185c9723994021c64475cd9c79eb504902 unchanged; fresh byte-identical verify passed and reading copy refreshed. Updated final-verification/integrity/scope/handoff records. This was metadata, not a toolkit defect; no source rewrite, final audit or archive.

## Coordinator round3 commentary gate accepted; redirect launched

Inspected HANDOFF/SCOPE, current review/scaffold and verification. Coordinator-gate.json confirms589exact scaffold intervals/1513reviewed units, valid current source locations, no errors, current byte-identical verify and refreshed reading copy on source81882bd610a4957489c1b839f5006a185c9723994021c64475cd9c79eb504902. Corrected source-root location metadata in same worker before acceptance; final editorial audit remains pending. Commentary writer explicitly stopped. Separate fresh-context round3_redirect launched with only its phase prompt/checkpoint/compact handoff. Input map/state pass-003-reviewed5bce75f2… unchanged,163851classified/5Unknown. Investigate current semantic question and residual rejections under evidence-policy; no terminal decision yet.

## Round3 redirect active — shared-target correction

Unique attempt analysis/redirect/round-003-shared-target-review; input pass-003-reviewed5bce75f2… and current source81882bd6… preserved. Q3-ORBIT-RETRACTION premise corrected by primary EB82BCS→EB94STA0506,X; evidence orbit-primary.json. Source/review correction belongs subsequent targeted commentary. Connected/static residual review ongoing; no terminal claim or classification mutation. Exact frontier in attempt FRONTIER.md.

## Round3 redirect complete — semantic correction, structural incomplete recommendation

Attempt analysis/redirect/round-003-shared-target-review/HANDOFF.md packages R3-ORBIT-SHARED-STORE: primary EB82BCS→EB94STA0506,X closes Q3 and proves local decrement/writeback. Connected lifecycle/helpers and independent residual RTS target-minus-one alternative investigated; no structural proposal. R2-RESIDUAL-FIVE updated with exact current complement, primary rejection review and gameplay unavailability review; fiveUnknown persist,163851/163856classified (100.00% rounded), pass-003-reviewed5bce75f2… unchanged. Source81882bd6… and ROM preserved. Targeted commentary correction/verification and coordinator reasoning inspection required before terminal incomplete acceptance; no empty disassembly cycle, no final editorial audit. No new toolkit issues found; NES-001 unchanged. No source/map/state/toolkit edits, cleanup/delete/archive/publication.

## Coordinator round3 redirect accepted; final commentary acceptance active

Redirect writer stopped with semantic-only ready R3-ORBIT-SHARED-STORE and structural-incomplete recommendation. Coordinator inspected candidate rejection reasoning and primary residual bytes/neighbor control flow/alternative encoding contexts; accepted current structural stopping rationale in coordinator-terminal-rejection-review.md. No useful revised structural test survives current evidence; no empty disassembly cycle. Resumed original separate commentary worker to apply exact shared-store correction and perform targeted final editorial acceptance/audit using valid prior review credit. Classification unchanged163851/163856,5Unknown; orchestration not complete until final commentary/audit/verification, document selection and acceptance checks pass.

## Round3 final editorial acceptance complete

Targeted R3-ORBIT-SHARED-STORE correction verified and Q3 superseded; shared EB94 store named explicitly. Preserved589/1513 valid reviews, refreshed2102 source-root references; no readability frontier. Configured final audit passed with fresh byte-identical rebuild and reading copy. Source SHA915c2611226283ff68796df1fc42535b853a4ae98fec85e105b76337d4c83474. See analysis/commentary/round-003/final-acceptance/HANDOFF.md, audit.json, scope.json and integrity.json plus commentary/editorial-audit.md. Historical records preserved. Classification remains163851/163856 with5Unknown, ROM/map/state unchanged; NES-001 remains. Writer stopped; no archive, cleanup/delete, publication or toolkit changes.

## Coordinator terminal handoff — justified incomplete

Sequential workflow reached terminal incomplete after accepted round3 redirect/rejection review and final targeted commentary acceptance. ROM classification:100.00% rounded (163851/163856classified;5Unknown), exact99.99694854018162%. Whole-ROM classification is NOT complete. Exact complement and per-bank counts in current-audit.json; current map/state and pass-003-reviewed checkpoint SHA5bce75f2ccd9d40874b60908a42454b3d0199aae21694d728893fbd0fa16ea47. Configured map/state validations passed.

Final source915c2611226283ff68796df1fc42535b853a4ae98fec85e105b76337d4c83474 passes fresh byte-identical editorial audit;589regions/1513units/2102valid source references, reading copy current. Orbit correction verified and all ready leads consumed. No pending source work or useful concrete structural next method remains on current evidence. Residual5bytes and mapper66 gameplay unavailability remain explicitly unresolved/resumable, not claimed successful.

Terminal result: analysis/TERMINAL-HANDOFF.md. Requirement ledger: analysis/coordinator-acceptance.md. Current primary acceptance evidence: analysis/final-acceptance/coordinator-verification.json and structural-validation.json; commentary/audit.json; analysis/coordinator-terminal-rejection-review.md. All phase writers stopped. Toolkit NES-001 unchanged; no new confirmed/suspected bugs.

Inspected scripts/archive.py selection contract; archive-options.json selects42additional final/history documents and explicitly omits only6duplicate historical instruction copies. Every unrecognized analysis/commentary Markdown accounted; no final conclusions/handoffs omitted. No archive executed, no cleanup/delete, no toolkit edits, commit or publication. ROM/configured binary unchanged; source/assets/evidence local and workspace retained. This completes coordinator orchestration only.

## Round4 user-directed fallback disassembly complete

Independently verified exact current internal-map complement14429(2),34292(1),85825(1),92149(1), total5<=10, then applied explicit user-directed generic Data/unknown meaning with Manual provenance via supported map.annotate; no residual research repeated. Prior code/data ambiguities and historical rejection/evidence records preserved, no new structural proof. ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown). This includes5Manual fallback bytes; evidence-backed Static bytes remain163851/163856 (99.99694854018162%). Counts:45464Code,85624Data,32768CHR Image;589regions. Per-bank counts, before/after hashes, exact authorization and API transcript: analysis/disassembly/user-fallback-five/{coverage,before,fallback,api-transcript}.json.

map.validate and configured checkpoint validation/generation/fresh byte-identical verify passed; maps/pass-004-manual-fallback.json and analysis/pass-004-manual-fallback-verification.json. State/current/checkpoint SHA4c1598d079fe7d72573fd268c8969e358debbe3039bc7048c7bcf8bcf463015d; original ROM unchanged. Existing commentary source915c2611… untouched; sequential commentary reconciliation and final review/audit pending. Compact phase handoff: analysis/disassembly/user-fallback-five/HANDOFF.md. No new toolkit issues found; existing NES-001 runtime blocker unchanged, no execution coverage/runtime success. No toolkit changes, archive/delete/publication/commit.

## Round4 sequential redirect closure complete

Current-source commentary/editorial gate complete per analysis/commentary/user-fallback-five/HANDOFF.md and audit:589regions/1513units, byte_identical=true, editorial_audit=true, no pending readability. Separate redirect closure in analysis/redirect/user-fallback-five/HANDOFF.md reused unchanged sound terminal rejection/primary evidence without residual research/runtime. R2-RESIDUAL-FIVE changed blocked→superseded-manual through explicit user authorization, never verified; no added/ready lead, proposed/accepted bytes0. Current checkpoint4c1598d0… and source35eda779… unchanged. ROM classification100.00% (163856/163856;0Unknown),163851Static+5Manual. Historical code/data semantics unresolved; NES-001 runtime unavailability retained. No map/source/toolkit changes, archive/delete/publication/commit. Parent final acceptance and retention review pending.

## Final coordinator acceptance — explicit five-byte exception

Prior goal handoff was terminal incomplete; this resumed turn made authoritative progress by applying the user-authorized fallback and completing sequential disassembly/commentary/redirect closure. Verified pre-mutation complement exactly14429(2),34292(1),85825(1),92149(1), total5<=10. Supported Manual Data annotations do not resolve prior return-code versus literal/padding ambiguity. Evidence-backed Static remains163851bytes; Manual user-directed fallback5bytes. No residual research reopened.

ROM classification: **100.00% (163856 / 163856 bytes classified; 0 bytes unknown).** Current state/map/checkpoint pass-004-manual-fallback SHA4c1598d079fe7d72573fd268c8969e358debbe3039bc7048c7bcf8bcf463015d. Fresh checkpoint and final strict editorial audit both byte-identical. Complete current-source readability589regions/1513units,2102valid references; final semantic review accepted, no pending ranges. Source35eda7796185d09cded3ce8e7a3bdeb3ae10bcfc100fe08d9a276eaf69837bc3; reading copy current. Separate phase workers stopped. R2-RESIDUAL-FIVE superseded-manual, not verified; no ready leads.

Coordinator independently checked exact contiguous full-ROM partition,589evidence-bearing regions,163851Static+5Manual provenance, four exact authorized ranges, state/map/checkpoint/frozen baseline identity, source/audit/verification identity and reading expansion. Configured map/store validations passed. ROM and configured binary hashes unchanged. Final acceptance machine report: final-acceptance/coordinator-verification.json; current conclusions: TERMINAL-HANDOFF.md; requirement ledger: coordinator-acceptance.md. Previous current audit, terminal handoff, ledger and machine report preserved under final-acceptance/user-fallback-five/prior-*; old commentary preserved in round-4/commentary. Historical investigation retained.

Inspected toolkit scripts/archive.py document-selection contract without executing archive. archive-options.json includes final fallback record, selects55additional durable Markdown documents and explicitly omits6duplicate instruction copies; no unaccounted Markdown. All final results/handoffs retained. No archive/delete/cleanup/publication/commit/toolkit mutation. NES-001 remains independently blocked: mapper66 gameplay/runtime/ending unavailable,0observed fetches; no compatibility or runtime completion claim. No new toolkit issues found. Coordinator workflow completes under explicit user exception, not a claim of all-byte structural proof.
