# Current coordinator status: terminal incomplete

Orchestration reached the documented terminal handoff after four sequential
disassembly/commentary/redirect rounds and coordinator primary-evidence rejection
review. Final editorial corrections and supported audit passed. ROM classification
remains INCOMPLETE: 100.00% (196,617 / 196,624 bytes classified; 7 bytes unknown).
Exact residual: $02411+3, $02F2F+3, $034A8+1. No blocked or interrupted phase remains.
Final checkpoint pass-004; final source rebuilds byte-identically; reading copy current.
See [terminal handoff](terminal-handoff.md), [coordinator reasoning](coordinator-terminal-review.md),
[final editorial acceptance](final-editorial-handoff.md), [completion audit](completion-audit.json)
and [document-selection check](document-selection-verification.json).
No archive, cleanup, publication, workspace deletion or toolkit modification occurred.
Historical progress below is preserved verbatim; earlier pending statements are history.

---

# Disassembly progress

Round 1 commentary complete on verified pass-001; next phase redirect. Current-source readability is complete, separate from incomplete whole-ROM classification and pending final editorial acceptance. Input checkpoint: initialized workspace (no classification). Output checkpoint: **pass-001**; intermediate pass-001a preserved. Scope is one substantive pass, incomplete whole-ROM classification.

ROM classification: 61.30% (120,527 / 196,624 bytes classified; 76,097 bytes unknown).

Classified code 13,723; generic/specific data 41,268; CHR image 65,536. Header16 is included in data. Counts derive from non-overlapping internal map regions, not raw export fallback or runtime coverage. [Exact counts](round01/counts.json).

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 456 | 5325 | 5781 | 2411 |
| 1 | 3861 | 64 | 3925 | 4267 |
| 2 | 2430 | 94 | 2524 | 5668 |
| 3 | 2431 | 224 | 2655 | 5537 |
| 4 | 0 | 1163 | 1163 | 7029 |
| 5 | 0 | 780 | 780 | 7412 |
| 6 | 0 | 3481 | 3481 | 4711 |
| 7 | 781 | 158 | 939 | 7253 |
| 8 | 2087 | 1057 | 3144 | 5048 |
| 9 | 0 | 0 | 0 | 8192 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 5004 | 5004 | 3188 |
| 13 | 0 | 7425 | 7425 | 767 |
| 14 | 1658 | 0 | 1658 | 6534 |
| 15 | 19 | 93 | 112 | 8080 |

Outside PRG: header16/16 classified; CHR65536/65536 classified. Unknown PRG complement totals76,097. Physical file offsets include16-byte header, effective bank contexts are retained in all Code views.

Verification: map.validate passed; [pass-001 verification](pass-001-verification.json) confirms generated/pass-001 byte-identical to unchanged input/game.nes. ROM SHA256 e52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435; map SHA256 826fd34f045baec1b44b4ea8926311a9dca5c582d1e3652f9f7d50dfa3932230. Baseline separately verified. Internal state analysis/state.json and portable map maps/current.json saved.

Gameplay: title, player-count, Elf selection, floor01 shooting/movement, password-entry cursor edits, artificial sourced floor79 password resume, floor79 shooting/magic input visited. Frame/roots and exact button releases/budgets are linked in [scenarios](scenarios.json). A3/A8=99 pretransition hypothesis failed to load final room from the chosen snapshot; floor79 remained visible. No final-floor/boss/ending or treasure-room visit claimed. Stage loader timing/contract is deferred with concrete investigation recipe, not exhausted.

Structural evidence: bank-aware actual fetch roots plus connected bounded static successors; map-side physical instruction conflicts rejected before annotation. Generic uniform non-code exact maximal runs inspected against available direct references and nearby boundary bytes, no overlapping mapped code; no semantic fill purpose claimed. CHR section role follows iNES storage contract. Two specific bounded password UI tables recovered from consumer/cursor constraints. RAM execution roots do not establish ROM origin.

Leads consumed: none (initial empty ledger). Produced L001 stage transition timing, L002 password validation/data consumers, L003 residual bank-aware static/data continuation; see leads.json. Outcomes and deferred prerequisites are in [phase handoff](round01/handoff.md) and investigation.md. Commentary reviewed all current classified source and unknown boundaries; see [commentary handoff](round01/commentary-handoff.md). No final editorial acceptance claimed.

Toolkit finding: NES-DOC-001 documented schema mismatch; workaround uses full buttons array and port1, [] releases. See [toolkit issues](toolkit-issues.md). Generic button/pressed calls were no-input attempts; their historical routes remain. Bridge externally terminated143; accepted evidence replayed and saved in shorter standalone batches. A later long gameplay replay also terminated143, with captures preserved and roots reproduced. Timeouts/budget stops were inspected as partial execution, not emulation failures.

Disk at handoff:24GiB free, scratch792KiB, durable round01183MiB (local snapshots/evidence). No toolkit edits, publishing or deletion; ROM remains unchanged.

Commentary: all182 code spans/6573 instructions and216 non-code boundaries reviewed; 881 descriptive code labels, shared RAM/field/register constants and182 compact units. Final fresh byte-identical verification passed and reading-after.asm refreshed. Source scope and unresolved loader/password/audio meanings: [commentary progress](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md). No deferred classified-source readability ranges. Final editorial_audit remains pending.

## Redirect r01-contracts started
Current-source gate satisfied (round01/commentary-handoff.md). Working L001 loader timing, L002 password decoder tables/failure tails, and L003 concrete residual control/data structures. Primary plan/evidence at analysis/redirect/r01-contracts/. Classification unchanged; no toolkit edits. Disk24GiB free, scratch792KiB.
Redirect r01-contracts intermediate: exact true loaderC40F found; supported transitionC73F and treasure-roomC69E decoded. Failed late patch premise corrected. Exit flags route reached post-stage mode4, not stage100. Explicit reloadC40F withA3/A8=99 now bounded runtime; primary snapshots saved incrementally. Password finite-index data and33-byte reject tail supported.36 accepted-control-flow frontier roots produced280 novel static instruction candidates; full current map remains unchanged. Initial all-region closure stopped atJSRs and produced no gain; improved frontier targets direct unknown callees/fallthroughs instead.

## Redirect r01-contracts handoff ready
All owned runtime/static sessions completed. Combined proposal7802 new bytes (Code6375,Data1427),3037 nonoverlapping rows, none accepted/annotated by redirect. Exact CPU views, evidence and recipes in analysis/redirect/r01-contracts/combined-proposal.json and handoff.md; L001/L002/L003 markedready with preserved outcomes/history. Unknown complement remains195intervals/76097bytes. Current map SHA826fd34f045baec1b44b4ea8926311a9dca5c582d1e3652f9f7d50dfa3932230 and input SHAe52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435 unchanged.

Main results: actual loader/fade/NMI contract, Morak vault UI and local exact combination validator; artificial active floor100 mechanics with explicit CHR presentation limitation; clean victory ending via supported main-driver branch and documented flags/return frame. Ending-9.png is primary victory capture. Broad progression/checklist updated. Password encoder/packer/threshold/remap/reject tails, all59audio commands/41handlers,968byte connected body,12ROMidentity bytes,35validated frontier roots and nametable/text residual/data copy structures packaged coherently. Loader variable-length/bank-changing stream grammar inspected; no whole-gap classification. Full current-source readability gate remains complete for pass-001; next accepted structural changes require full commentary again, final editorial acceptance still pending.

No new toolkit findings this pass; NES-DOC-001 remains one confirmed documentation mismatch with workaround, no blocker. No toolkit/source/map edits, publication/archive/deletion. Handoff is ready structural progress, not terminal exhaustion; productive deferred frontier and exact reasons retained in handoff.
Final storage check:24GiB free, scratch792KiB; attempt research465MiB including selected frame/snapshot evidence and bounded decoded/context records. No storage blocker.

## Redirect r01-continuation resumed
Coordinator rejected early packaging because coordinator-request/batch-completion was not a substantive deferral. Preserve r01-contracts completed handoff/proposal unchanged. Continue same redirect through treasure-room/mode2 contract, ACbit0 writer, loader grammar/bank endpoints, CHR restore precondition and obvious postcall contracts. New evidence at analysis/redirect/r01-continuation/. Existing7802-byte proposal remains pending independent review; map/source untouched.
Redirect continuation: AC natural game-logic writer resolved via type4B pickup, independently exercised with playerposition-only edit (AC62→63; actual23BF..23C5 fetches). C69E demo entry bounded test completed100frames; initialized stage100/mode2 with synthetic-input helper, not claimed ordinary treasure room. CHR stale-restore premise corrected: actual NMI writes CHR4/5 from per-stage decoded0B/0C everyframe; source endpoints now investigated. Primary results at analysis/redirect/r01-continuation/results.md. No classification/map/source change.
Redirect continuation current checkpoint: see analysis/redirect/r01-continuation/current.md for authoritative corrected findings.95stream consumer/parser proof supports19103compressed bytes, all next-pointer constraints and3runtimeendpoint samples pass. NMIanimation fully explains finalstageCHR4/5 pair, staleUIrestore premise rejected. Ordinary treasure floor4 timedcoinroom reached fromC738; corrected predecessor/password flags distinguish it fromdemo100 and unanchored101layout. Collection20frame call timedout/exited1; bounded10frame capture-preserving probe now running. Postcall13contract roots70novelinstructions142bytes inspected; no further arbitrary state forcing planned.

## Same redirect continuation completed — ready independent disassembly
Substantive closure now covers all previously deferred concrete avenues. Combined proposal analysis/redirect/r01-continuation/combined-proposal.json:28,828unknown bytes (Code7159/Data21669),3513rows, increment21026 over preservedr01-contracts7802; zero proposal overlap, zero existingannotation overlap, zero skippedpartialclaims, zero acceptedbytes. Leadpartition L00123278/L002175/L0035375. Independent95container grammar/endpoint proof and3actualconsumer samples support19103compressed bytes. Natural game-logicAC producer exercised byposition-only pickup. CompleteC69E test proved demo; ordinary timedtreasurefloor4 confirmed via14password/header predecessor constraints, coin score1998→1999 and timer30→29. CHRrestore premise disproved by decodedselectors and actualNMIanimation. Queue/spawn/actor postcalls followed through normal returns; actorphase table448bytes proven; BF92 fullsemanticlayout barrier localized,110clear genericdata bytes proposed instead of leftunknown.

Allthree leads ready with preserved attempt/outcome history; scenarios/unknownledger/current/handoff updated. Actual residual76097bytes/195intervals unchanged until annotations. InputSHAe52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435; map/stateSHA826fd34f045baec1b44b4ea8926311a9dca5c582d1e3652f9f7d50dfa3932230; commentarygame.asmSHA72bd8a4ca705e77e4625f277bc703db8706152d6db5d2306a96f28bbb0d8e815 unchanged. No map/source/toolkit changes, archive/publication/cleanup. Allownedprocesses completed, no livehandle. Disk24GiBfree, scratch792KiB, continuation224MiB. No new toolkitissues; persistentNES-DOC-001 documentation mismatch/workaround/no blocker. No terminal exhaustion claim. Exact substantive remaining constraints and generic fallback review in continuation/handoff.md.


## Round 2 — one disassembly pass completed (incomplete ROM)

ROM classification: 75.98% (149,401 / 196,624 bytes classified; 47,223 bytes unknown).

Input pass-001; output **pass-002-final** (pass-002 intermediate retained). Accepted all3,513 proposed rows/28,828bytes after independent primary review, plus46connected generic Data bytes. Code20,882; Data62,983 (includes header16); Image65,536. Exact internal counts: [round02/counts.json](round02/counts.json). No unknown export fallback counted.

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 1631 | 6223 | 7854 | 338 |
| 1 | 4424 | 65 | 4489 | 3703 |
| 2 | 3440 | 653 | 4093 | 4099 |
| 3 | 4523 | 269 | 4792 | 3400 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 854 | 264 | 1118 | 7074 |
| 8 | 3006 | 1176 | 4182 | 4010 |
| 9 | 0 | 1 | 1 | 8191 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 753 | 5837 | 6590 | 1602 |
| 13 | 106 | 7426 | 7532 | 660 |
| 14 | 2126 | 0 | 2126 | 6066 |
| 15 | 19 | 93 | 112 | 8080 |

Header16/16 and CHR65,536/65,536 classified. Remaining unknown47,223 in231physical intervals, exact [complement](round02/unknown-complement.json).

Validation passed; [final verification](pass-002-final-verification.json) confirms byte-identical generated/pass-002-final against unchanged input. Map SHA256 2943850bae5b56f2e68bbc89cc0c9c366574fb14ce41f5be18f070d365b0e3e2; ROM SHA256 e52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435. map/state saved. Source commentary/source remains unchanged; **full current-source commentary is now required** for expanded map, with final editorial acceptance still pending.

L001/L002/L003 verified for their structural proposals; no natural victory/all-selector reachability claims. Primary review [round02/review.md](round02/review.md), per-row [review](round02/row-review.json), [handoff](round02/handoff.md). Reused prior gameplay/routes and parser primary proof; no new execution coverage measured. Broad progression includes ordinary timed treasure, active artificial final floor and clean artificial ending; C69E demo/stage101 corrections retained. No unchanged experimental retries.

Persistent NES-DOC-001 remains documented with workaround, no blocker; no new toolkit issues found. See [toolkit issues](toolkit-issues.md). No toolkit edit, source regeneration over commentary/source, archive/publication/cleanup or ROM change. Disk24GiB free, scratch792KiB at initial check; final storage check follows. This is an easy-gain phase handoff, not terminal exhaustion.

## Redirect r02-source-contracts active
Round2 current-source gate satisfied by analysis/round02/commentary-handoff.md; input pass-002-final unchanged149401classified/47223unknown. Research plan/current at analysis/redirect/r02-source-contracts/. Scanned mapped execution views and rooted direct edges, ordinary fallthroughs and proven-helper returns; provisional261/273/651byte batches overlap and await review/merge. New bank-aware return-contract analysis active. Large residual text/audio/bitstream data candidates receive bounded consumer/boundary/conflict inspection; no speculative semantic segmentation. Stale lower1 C423 call view rejected against explicit preceding lower0 mapper contract. No source/map/toolkit/ROM edits or runtime replay.

## Round2 redirect complete — ready independent round3 review
Current-source gate remains analysis/round02/commentary-handoff.md on unchanged pass-002-final. Ready L004/L005 at analysis/redirect/r02-source-contracts/handoff.md propose44990unknownbytes (Code8065/Data36925),3851rows, zero overlaps/partial claims/unofficial instructions; accepted0. Actual149401classified/47223unknown231intervals unchanged. Exact proposal-subtracted2233bytes69intervals is hypothetical; refreshed actual complement/dispositions and verification are in the attempt directory.

All5current indirect sites audited: action9/object11/geometry8/summary6/NMI19, plus attract16/audio-event14. Connected handlers/ordinary successors/normal returns and literal bank/CHR contracts followed to no supported new roots. Corrected overbroad generic7CB1..7F59 using new9D92attractcode; currentgenericv3 preservesprefix and separately bounded selectorstream. SevenDMC descriptors independentlyanchorfixedsamplebacking. Existing mapregion5847 supplemental view1/2 must be removed in disassembly, retaining primaryactual0/2; proposed post-loaderfixedviews corrected1/2. Two small idiom/RAM-reset proposals retain explicit static-only reachability limits.

No terminal exhaustion or whole-ROM completion; new accepted scope requires full preserved-source commentary. Prior broad gameplay/scenarios reused without replay or emulator edits. ROM/map/source hashes unchanged; map.validate passed. PersistentNES-DOC-001 only;no newtoolkitissues. No toolkit/source/map/ROM mutation,archive/publication/cleanup;ownedhandlesclosed,23GiBfree,scratch792KiB,attempt19MiB. Allhistoricalevidence retainedlocal.


## Round 3 — one disassembly pass completed (ROM incomplete)

ROM classification: 98.86% (194,391 / 196,624 bytes classified; 2,233 bytes unknown).

Input pass-002-final; output **pass-003-final**. Accepted all3851rows/44990bytes: Code8065/Data36925, allStatic. Total Code28947/Data99908(includes header16)/Image65536. No proposal row rejected. Both tiny code claims accepted with localized structural contracts and explicit reachability limits. Corrected oldregion5847 view: removed stale1/2, preserved observed0/2 and physicalCode. Exact [review](round03/review.md), [row audit](round03/row-review.json), [domains/DMC/generic audit](round03/structural-audit.json), [counts](round03/counts.json), [residual](round03/unknown-complement.json).

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 1645 | 6225 | 7870 | 322 |
| 1 | 7198 | 606 | 7804 | 388 |
| 2 | 4672 | 3296 | 7968 | 224 |
| 3 | 6776 | 815 | 7591 | 601 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 860 | 7310 | 8170 | 22 |
| 8 | 3576 | 4562 | 8138 | 54 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 1356 | 6331 | 7687 | 505 |
| 13 | 265 | 7872 | 8137 | 55 |
| 14 | 2580 | 5550 | 8130 | 62 |
| 15 | 19 | 8173 | 8192 | 0 |

Header16/16,CHR65536/65536 classified. Unknown2233bytes in69intervals. Validation passed; [checkpoint verification](pass-003-final-verification.json) confirms byte-identical generated/pass-003-final. Map SHA256d3691371067cb462e779cea3ecd81f3bdc573345d135dea3b2b3a770733f4be9; ROM unchanged. Source/commentary untouched (game.asm SHA256629a60cc3395edd8e1b180601b1d08ecf8a982112de3921cf32bac25f26ab670); full current-source commentary now required before redirect/editorial acceptance. Current-source readability remains complete only for prior map.

L004/L005 verified structural proposals; no all-selector natural reachability or new execution coverage claimed. Prior broad gameplay evidence reused: floor1/79, ordinarytreasure4, demo, final-item and clean artificial ending. No unnecessary replay. Stale generic7CB1row hash corrected in independent audit only; accepted exactprefix ends7DA2, code/selector/NMI split preserved. Historical broad claim remains superseded.

Operational note: first annotation attempt used removed nonzeroID and server rejected it; no state was saved. A prematurely launched pass-003 checkpoint therefore duplicates the unchanged input map and is preserved as procedural history. Corrected annotation used ID0 allocation; substantive output is pass-003-final. This is not a toolkit defect.

Persistent NES-DOC-001 confirmed documentation mismatch/workaround/no blocker; no new toolkit issues found. [Toolkit issues](toolkit-issues.md). No toolkit/ROM/commentary changes, cleanup, archive or publication. This is an easy-gain handoff, not terminal exhaustion; residual code/data boundaries need redirect after current-source commentary.

Round3 final storage23GiB free; scratch792KiB, round03 evidence4.4MiB. All owned servers/checkpoint handles completed; no live process remains. No historical evidence deleted.


## Round3 redirect — r03-residual-contracts ready

Current-source gate complete for pass-003-final (source859033eea96042a82e505f2f4ca7adba06938ace973d2df72c953af63beade55). Actual map remains194391classified/2233unknown in69intervals; no accepted bytes or new execution. L006 proposes2226Static bytes (812Code/1414Data),436rows, plus fixedC59A3/7 execution-view supplement. Exact direct8641 root, envelope stack continuation, command dispatch, independently bounded data and localized standalone routine contracts documented in [review](redirect/r03-residual-contracts/review.md), [proposal](redirect/r03-residual-contracts/combined-proposal.json) and [handoff](redirect/r03-residual-contracts/handoff.md). Three fragments (02411..02414,02F2F..02F32,034A8..034A9) remain actual code/data ambiguities, hypothetical7bytes after full acceptance; no automatic all-gap fallback or missingcaller veto. Boundary/consumer/conflict inspection supports genericData where exact semantics remain unresolved. No promising supported continuation deferred; prior broad gameplay/5indirect domains reused without unchanged replay. Not terminal exhaustion or fullROM completion. No toolkit issues found this pass; NES-DOC-001 persists nonblocking. ROM/map/source/state/toolkit unchanged; no archive/publication/cleanup. No live owned handle. Storage23GiBfree; scratch792KiB; evidence2.1MiB.


## Round4 disassembly active

Independent L006 review in analysis/round04; input pass-003-final map d3691371067cb462e779cea3ecd81f3bdc573345d135dea3b2b3a770733f4be9 and current-source gate859033eea96042a82e505f2f4ca7adba06938ace973d2df72c953af63beade55 confirmed. Actual194391classified/2233unknown unchanged pending acceptance. Exact per-row bank-aware decoding, finite consumer/boundary inspection and standalone routine review underway. Seven local fragments retained for independent evaluation; no terminal exhaustion claim. No replay/source/toolkit/ROM changes.


## Round4 — one disassembly pass complete (incomplete ROM)

ROM classification: 100.00% (196,617 / 196,624 bytes classified; 7 bytes unknown).

Accepted all436 L006 rows/2226bytes, Static Code812/Data1414. Current totalsCode29759/Data101322(includes16header)/Image65536. Inputpass-003-final; outputpass-004, mapSHA25660ee2e1e691387c21ace16f17981ce0ef51d1c4e2fd8352d869d91a9944af8e6. Independently decoded every proposed instruction in exact bank context and verified physical hashes/nonoverlap; primary routine, finite-data and generic-data evidence in [review](round04/review.md) and [row audit](round04/row-review.json). Added C59A3/7 supplemental view retaining observed1/2 and provenance. No rejected proposal rows. Three previously withheld fragments remain unknown:02411+3,02F2F+3,034A8+1; localized ambiguity/retry conditions preserved.

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 1669 | 6523 | 8192 | 0 |
| 1 | 7265 | 920 | 8185 | 7 |
| 2 | 4687 | 3505 | 8192 | 0 |
| 3 | 7082 | 1110 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 860 | 7332 | 8192 | 0 |
| 8 | 3630 | 4562 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 1692 | 6500 | 8192 | 0 |
| 13 | 265 | 7927 | 8192 | 0 |
| 14 | 2590 | 5602 | 8192 | 0 |
| 15 | 19 | 8173 | 8192 | 0 |

Header16/16 and CHR65536/65536 classified. Internal exact [counts](round04/counts.json), [residual](round04/unknown-complement.json), [validation](round04/validation.json), [fresh byte-identical checkpoint](pass-004-verification.json). Seven unknown bytes remain despite rounded100.00%; no whole-ROM completion or terminal exhaustion claim.

Current commentary/source preserved SHA256859033eea96042a82e505f2f4ca7adba06938ace973d2df72c953af63beade55. Full current-source commentary is required for expanded map before fresh redirect; prior editorial gate covers input map only. Broadfloor1/79/treasure4/demo/finalitem/clean artificial ending and prior finite consumers reused, no new gameplay/reachability claim or redundant replay. No additional concretely supported connected gain found. L006 verified with exact history; source/table identities and seven local rejections retained.

Review-script request-counter/length variable collision caused initial assertion; corrected complete audit passed. API application preceded corrected audit due sequencing error, but no checkpoint was accepted until full audit passed; no structural candidate defect or toolkit defect inferred. No toolkit/source/ROM modification, archive/publication/cleanup. Persistent NES-DOC-001 documented with workaround; no new toolkit issues found ([report](toolkit-issues.md)). Storage23GiBfree; scratch792KiB; owned servers closed.


## Round4 commentary — current-source readability complete

Current-source readability is complete for pass-004: all 7,135 scaffold entries and 695 meaningful routine/structure units are reviewed, with no classified-source readability range deferred. Carried 6,504 unchanged physical code fragments and 649 valid earlier units; added explanations for all 812 new code bytes and 1,414 data bytes. The entire previous commentary is preserved at analysis/round-4/commentary-pass003, including frozen baselines, assets, source, review and reading copies.

The value-summary UI now has modal scratch aliases, decimal conversion/control labels and its fixed caller's 3/7 bank context. C59A retains both static 3/7 and observed artificial 1/2 views. Audio notes explain envelope-handle restoration and synthetic-RTS dispatch. Palette editor and uploader have complete mechanical explanations without claimed natural callers; repeated pointer-byte reads and the one-byte OAM variant remain exact actual behavior. Data notes cover the demo-reader template, finite direction/class/equipment grids, OAM/palette/glyph templates, summary fields and generic payloads with honest limits. Two stale Unclassified call aliases and the obsolete transient-store boundary uncertainty were corrected. A new palette symbol initially collided with a prior bank-local name; verification caught the operand change, and the distinct SummaryValuePaletteCpu restored exact bytes before acceptance.

Seven bytes remain structurally unknown in three explicit intervals: physical $02411+3 and $02F2F+3 are plausible JMP thunks versus payload; $034A8+1 is a constant versus overlapping instruction ambiguity. These have honest source notes, without classification edits or exhaustion claims. Original actor/art/music names, generic fine table layouts, standalone utility callers and the suspicious uploader intent remain unresolved meanings, not skipped commentary. Classification remains 196,617/196,624 (rounded 100.00%); Code 29,759 / Data 101,322 / Image 65,536. Whole-ROM completion is not established.

Fresh verification passed byte-identical after the last source edit, and reading-after.asm was refreshed afterward. Final editorial audit remains reserved for final acceptance. No redirect, toolkit/ROM/map/state change, archive, publication or cleanup. No live owned process. No new toolkit issues found; persistent NES-DOC-001 retains its nonblocking workaround (analysis/toolkit-issues.md). All source/assets/traces stay local.

[Handoff](round04/commentary-handoff.md), [frontier and exact hashes](round04/commentary-frontier.json), [verification](../commentary/verification.json).


## Round4 redirect — r04-fragment-contracts

Pass004 map/source unchanged;196617classified/7unknown. Corrected-premise fragment/target/stack/bounds review, fresh alternate9498 decode, exact864E JMP twin and zero-omission current-code-view reference audit found no supported classification or justified revised discrimination. [Review](redirect/r04-fragment-contracts/review.md), [handoff](redirect/r04-fragment-contracts/handoff.md). L007 rejected with precise local limits; proposed0/accepted0. Coordinator must inspect terminal rationale. Three stale helper comments recorded for separate final editorial correction. Prior broad gameplay/finite graphs reused. No new toolkit issues; NES-DOC-001 nonblocking. No ROM/map/state/source/toolkit mutation or live owned process.


## Final editorial acceptance

Passed supported final audit after targeted stale-helper and score-clamp prose/name repairs and review metadata contract repairs. All 7,135 scaffold entries and 695 distinct units reviewed; audit counts 6,906 region-unit attachments. Fresh byte-identical rebuild and refreshed reading copy passed. Classification remains 196,617/196,624, seven unknown (rounded 100.00%, incomplete). Scope, audit failures/repairs and uncertainty: commentary/editorial-audit.md; exact hashes and compact handoff: analysis/final-editorial-hashes.json and analysis/final-editorial-handoff.md (paths workspace-relative). No ROM/map/state/toolkit edit, archive, cleanup, publication or live owned process. No new toolkit issues found; NES-DOC-001 nonblocking.


## User-authorized final Manual fallback — disassembly complete

ROM classification under user exception: 100.00% (196,624 / 196,624 bytes classified; 0 bytes unknown). Proven structural bytes remain 196,617; seven bytes are separately Manual generic Data fallback, unknown meaning, with prior code/data ambiguity explicitly preserved. Exact pre-mutation complement 9233+3/12079+3/13480+1 passed <=10-byte guard; no additional bytes or proof were inferred. All PRG banks now 8192 classified/0 unknown; bank1 contains8185 proven+7Manual. Header16 and CHR65536 unchanged. Code29759/Data101329/Image65536.

Supported map.annotate/save/export and validation passed; portable map explicitly retains Manual. Fresh checkpoint pass-005-manual-fallback is byte-identical; mapSHA256 a29f30b1c5d80d29d1528a2673444f7e9874e11d567dda40d58d63c149621077. [Authority, old ambiguity, counts and next-phase handoff](final-fallback/user-manual-20261213/handoff.md); [verification](pass-005-manual-fallback-verification.json). Prior source/reading copy and all historical evidence preserved. Next: current-source commentary integration and final audit. No redirect research, ROM/toolkit changes, archive/publication/deletion or live owned process. No new toolkit issues found; NES-DOC-001 remains nonblocking.

## Final fallback commentary and editorial acceptance

Completed all current classified-source readability for pass-005, preserving the previous entire commentary under analysis/final-fallback/commentary-pass004. Reconciled all 7,135 reviewed scaffold entries to current map/state; retained all 695 valid unit reviews and changed only three local Manual fallback ambiguity comments. Supported strict editorial audit passed, including fresh byte-identical verification and refreshed reading copy. No pending commentary/editorial scope. Seven Manual bytes remain unknown in meaning and retain prior local code/data ambiguity; proven structural evidence remains 196,617 bytes. Reports/hashes: analysis/final-fallback/commentary-handoff.md, commentary-editorial-report.md, commentary-hashes.json. Coordinator terminal/current-completion audit remains separate.


## Coordinator final exception acceptance

ROM classification: 100.00% (196,624 / 196,624 bytes classified; 0 bytes unknown).
Evidence-backed196617 plus explicit user-directed Manual Data7; no new structural
proof or invented meaning. Exact authority/ranges/prior ambiguities retained in
final-fallback/final-conclusions.md and current terminal-handoff.md. Separate phases
completed; supported final editorial audit passed7135regions/6906attachments and
695distinctunit reviews; fresh byte-identical verification/readcopy passed.
Coordinator supplemental strict audit confirms exact current baseline/inventory,
unchanged prior regions, only3Manual additions, Code-unit containment and hashes.
Store/map validate; checkpointpass-005-manual-fallback byte-identical.
Archive options include all45additional final Markdown and omit12duplicate
instruction scaffolds only; unrecognized0. Full prior terminal/commentary retained.
Completion audit:completion-audit.json; exact final hashes:final-fallback/current-hashes.json.
No required work remains under exception; semantic/proof limits persist explicitly.
No archive/delete/cleanup/publication/ROM/toolkit edits. No new toolkit issues found;
NES-DOC-001 remains nonblocking. All internal artifacts remain local.
