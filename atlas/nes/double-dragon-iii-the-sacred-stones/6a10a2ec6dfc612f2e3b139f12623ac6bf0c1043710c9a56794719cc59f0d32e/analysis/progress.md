# Disassembly progress

Round 01 disassembly active. Baseline established and verified byte-identical at generated/baseline; input unchanged. Mapper 4, 16 physical 8 KiB PRG banks, 128 KiB CHR. Live JSON-RPC serve process via analysis/scratch/rpc.py (file request transport; sandbox prohibits UNIX sockets). No map annotations yet. Startup reached frame 102 with 1,084 unique ROM instruction starts, 1,147 contextual roots; aggregates not dropped. Detail capacity zero deliberately discards detail, preserves coverage. Explicit bounded frame runs timeout after partial progress (default 1s and explicit 30s); state inspected after each. Evidence: analysis/evidence/api.json, discovery-initial.json, title.ppm. Baseline raw fallback is not classification. Current scenario: Start held 30 frames then release, pending completion. No interruption or toolkit edits.

Recovery: own file-transport race killed initial serve process before coverage was saved. Its trace is lost and will not support annotations; initial static discovery/captures remain. Fixed helper with atomic request-file replacement and retained helper in scratch. New server session 23811. Replayed startup 600 frames, tracing disabled, 30,000,000-operation ceiling and 30s timeout; completed in ~20s. Durable snapshot analysis/evidence/startup600.snapshot.json. Baseline not rerun.

First durable classification: 1,337 bytes accepted observed ROM instructions in 56 contiguous spans, plus 16-byte iNES header, 6-byte interrupt vectors and 131,072-byte CHR image region. Filtered RAM contextual roots from ROM annotation. State saved to analysis/state.json; maps/current.json validated/exported. Supporting contexts and exact spans saved under analysis/evidence. Prior lost-session observations are excluded. Game title confirmed DOUBLE DRAGON at frame600. Start at frame600 did not enter play by frame661 (still title animation); advancing title wait with trace disabled next.

Identification corrected at settled title frame1261: DOUBLE DRAGON III / The Sacred Stones. Initial animated partial title had hidden sequel name. DD1 guide/GG hypotheses rejected for version mismatch; no memory edits made from them. $19 has widespread temporary use and is not a supported stage selector. Research redirected to DDIII.

Natural progression: settled title1261 -> Select1/release15 -> Start1/release60 reaches Game Mode menu1338 -> Start1/release60 enters opening story1399. Additional Start1/release60 plus 8×(Start1/release10) advances story to black transition1548. All accepted trace remains live and snapshots/captures retained (game1399, story1460, post-story). Route analysis/evidence/play-route.json. This is forward natural input progression, no RAM edits yet.

Static batch: discovery from validated vectors + observed roots, max_instructions15000 produced3128 contextual candidates;4384 new candidate bytes. Inspection found conflicting alternate instruction starts at physical $1CCFE/$1CCFF/$1CD00; excluded those overlapping claims. Other connected official-opcode/control/stack/consumer paths annotated Static with exact views, preserving mapper/call stops and indirect-dispatch diagnostics. See static-candidates.json/static-new.json/static-conflicts.json. Natural reachability not implied.

Second session exited143 without a toolkit error; static state/checkpoint remains authoritative. Lost later trace will not support annotations. Changing transport lifecycle: self-contained direct stdio batch owns serve subprocess and saves coverage/state before exit. Clean combat and ending snapshots retained. Runtime findings: natural USA dojo/combat frame1788; external F6=1 modifies dialog rather than stage (rejected). Restored clean and patched $35=1; local main-loop consumer diverts into EF56 ending sequence, observed ending narrative explicitly names defeated Princess Noiram (complete-flag.png). Artificial ending only. Stage shortcut experiment derives loader E31E from source: $35 bit6 preservesF3; synthetic JSR returnE299 at stack1FC/1FD resumes mainE29A, SPFB. Finite correct-game GG stage codes corroborate local F3 initializer at physical1E338; selectors3/5/8/10 correspond China/Japan/Italy/Egypt, mission046F1/2/3/4. These hypotheses are tested by full initialized state/frame/execution, not writes alone.

Stage batch v1 failed: E31E loader requires effective bank12/13 for $8978 call, but combat snapshot supplied4/5. All four attempts froze at CPU B889 with corrupted stack; no successful later-state claims, and no new classified instructions (capture enabled after freeze). Evidence stage-experiments.json, direct-stages.log. Corrected v2 uses clean game1728 snapshot with12/13 and tests China only before broader replay. Snapshot/trace artifacts preserved; synthetic targets themselves prove nothing. Ending and natural dojo results now included in scenarios.json. This is a materially changed bank precondition, not a repeated unchanged retry.

Corrected China reinitialization succeeded (china-v2.png): initialized forest, Billy and HUD, jumping/attack after right+A+B30 frames; effective12/13/14/15, not frozen. Imported game1728 snapshot, stepped one instruction boundary, wrote RAM$35=40,$F3=03,$046F=01,$01FC=[99,E2],setPC=E31E/SP=FB;90frames traceoff then30frames traceon. Evidence stage-experiments-v2.json, contexts-china-v2.json, china-v2.snapshot.json. Added4,495 observed code bytes from durable corrected experiment. Generic data inspected six full physical banks0-3/6-7 (pointer/record/repeated tile-coordinate data), plus exact repeated runs elsewhere;49,776 data bytes. No semantics/table layout inferred from generic role. Durable data-bank-inspection.json and noncode-pattern-runs.json; map validated. Checkpoint pass-001-gameplay byte-identical, mapSHA c8a0e231ff602879fa0c5fbae451606422e11c865b540fff86d7e82606e2db59. Corrected Japan/Italy/Egypt recipe batch next, preserving per-scenario contexts.

Japan/Italy/Egypt corrected initialization all succeeded, visible/exercised states (japan-v2.png bamboo village, italy-v2.png ruins, egypt-v2.png platform gap/statue). Each restored clean12/13 snapshot, usedF3=05/08/0A,mission046F=02/03/04 and identical supported loader/stack contract;90frame load then30right+A+B. Per-state snapshots,contexts and stage-experiments-v3.json retain accepted artificial execution; no natural progression claim. Testing supported terminal location index0E (explicit consumers compare0E) for final-room/boss, plus advancing artificial ending narrative with10Start1/release10; bounded final gameplay batch.

Data review supplement: data-banks-full.png displays every byte of selected banks0-3/6-7; pointer bands transition into repeated row/coordinate/attribute patterns with same layouts across bank boundaries and final-byte bank markers. Current static/observed code is disjoint. Nearby fixed-bank indirect record consumers and stage-dependent pointer fetches inspected in reset/game-init/stage-loader decodes; original exact table partitions and individual consumers remain unresolved, so annotations deliberately generic Data. This is positive repeated-record/pattern evidence, not non-execution inference. Remaining materially ambiguous mixed code/data banks stay unknown outside supported slices.

Final location0E reinitialization succeeded visibly (final-room.png, Egyptian interior; no boss sprite observed in30-frame exercise). Ending Start1/release10×10 retained first ending narrative panel; credits/terminal return not reached. Both are artificial visits, not a natural defeat claim. Snapshots and accepted contexts-final-ending.json persisted before a later exit143 interrupted final classification save. No trace-dependent annotation is assumed from interrupted unsaved state; saved contexts will be merged in short metadata-only batch. Exact cause of exit143 remains uncertain (environment/process lifecycle), not a confirmed toolkit defect. Replaying exact original title snapshot600 Start1/release60 to restore a separately named durable title-context artifact; original shared scratch context filenames were superseded accidentally, so immutable per-scenario names and combined context file are used now. Historical checkpoint maps retained.

## Round01 disassembly final checkpoint — incomplete

ROM classification: 75.62% (198239 / 262160 bytes classified; 63921 bytes unknown).

883 regions: Code17,369; Data49,798; Image131,072. Observed9,625 bytes; Static188,614 bytes. Structural roles all carry evidence; Code regions explicit CPU/effective-bank views. Execution coverage separate: 5610 distinct immutable ROM instruction starts retained in combined durable contexts; artificial stage/ending evidence is included, so this is not natural campaign reachability. Detail traces deliberately capacity0; aggregate samples saved.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 1064 | 0 | 7128 |
| 5 | 1587 | 130 | 6475 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 2006 | 71 | 6115 |
| 9 | 3209 | 0 | 4983 |
| 10 | 2018 | 28 | 6146 |
| 11 | 0 | 325 | 7867 |
| 12 | 1278 | 34 | 6880 |
| 13 | 65 | 0 | 8127 |
| 14 | 3901 | 0 | 4291 |
| 15 | 2241 | 42 | 5909 |

Header16 bytes Data. Every CHR8KiB bank0–15:0code/8192image/0unknown (total131072). Unknown complement and count report: evidence/final-counts.json.

Final map/state validation succeeded; maps/current.json and analysis/state.json saved. Checkpoint maps/pass-001-disassembly.json, source generated/pass-001-disassembly, verification analysis/pass-001-disassembly-verification.json: byte_identical=true; ROM SHA256 unchanged6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e; mapSHA58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee.

Final static pass:3372 supported new bytes; false conditional fallthrough exclusions4newbytes, plus neighboring ambiguousRTI not accepted. See evidence/final-static-review.md. No data-bank code conflicts in expanded6942-root closure;22indirect-dispatch diagnostics persist. Final-room/ending batch had partially auto-persisted166 observed bytes before exit143; reloaded map plus durable final-context metadata verified those accepted fetches. Explicit final save/checkpoint includes them. Historical checkpoints preserved.

Easy-gain pass ends incomplete, not terminal exhaustion. Redirect questions: bank-aware indirect dispatch/object entry contracts; unknown bank11 music data and bank10 boundaries; fixed-bank mixed tables; boss trigger atF3=0E; ending panel advance/credits timing. Current-source readability belongs next commentary phase. No toolkit issues found; see [toolkit issues](toolkit-issues.md). Own helper lifecycle/race issues and unknown exit143cause are documented above; no toolkit edits. Disk~29GiB free, scratch80KiB/evidence111MiB; no cleanup performed.

## Round01 commentary active — first verified semantic batch

Input pass-001-disassembly map SHA256 58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee. Commentary prepared with frozen baseline; structural map/state unchanged. Object state, animation, fixed-point movement and pair descriptor prose added in banks4/5; shared aliases in commentary/source/constants.inc. Fresh commentary/verification.json confirms byte-identical. Full current-source scope remains active, exact pending frontier in commentary/review.json and analysis/commentary/remaining.json. Continue this commentary phase; no redirect handoff or editorial audit yet. No toolkit issues found.

Round01 commentary batch2: surface processing/status queue and opponent decisions in PRG8/9 now mechanically explained. Target-field alias interpretation corrected for compact slot-relative layouts. Fresh byte-identical commentary verification passed; no structural changes. Exact pending entries remain in commentary/review.json and analysis/commentary/remaining.json. Commentary continues.

Round01 commentary batch3: audio driver bank10 mechanically explained and audio fields symbolized. Fresh byte-identical verification/reading refresh passed. Code banks12/13/14/15 remain; unknown boundary notes are present but pending adjacent-source review. Exact frontier analysis/commentary/remaining.json. No toolkit issues found.

Round01 commentary batches4/5: stage input/script/spawn mechanics and fixed-bank14 PPU/background/camera/renderer mechanics now explained. Fresh byte-identical commentary verification passed. Fixed-bank15 code plus unknown-boundary/consistency review remain. Exact remaining.json refreshed. Maps/state unchanged; no toolkit issues found.

## Round01 commentary complete — ready for redirect

All currently classified source now mechanically named/commented, including17369code bytes; full1165-entry inventory and326units reviewed. All282unknown boundaries explicitly explained;63921bytes remain structurally unknown. Fresh commentary/verification.json byte_identical=true and reading-after.asm refreshed. Map/state/frozen baseline hashes unchanged58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee; ROM unchanged. No readability backlog; final editorial audit reserved. Compact handoff analysis/round01-commentary-handoff.md; precise assessment analysis/commentary/readability-assessment.json; questions commentary/uncertainties.md. No toolkit issues found. No archive/delete/publish/toolkit/input changes.

## Round01 redirect active

Attempt analysis/redirect/round01-20261204-a/plan.md. Input pass-001-disassembly unchanged mapSHA58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee; commentary gate complete. Investigating Q01 dispatch/handler contracts,Q02 audio consumer boundaries,Q03 narrow adjacent tables,Q04 finalboss/ending. Structural proposals only; no map changes. Disk28GiB free; scratch retained.

Redirect round01 active: analysis/redirect/round01-20261204-a/findings.md preserves connected dispatch/audio/Q03/finalroom findings and current-source safeRAM/callee continuation refinement. Audio79descriptor/9965event consumer graph supports audio tail noncode. Ending timer shortcut reached stable The End, terminal fetches retained; finalroom scriptedkind1A encounter and onewaveadvance recorded. Structural map/source remain unchanged. Globalv2 candidateunknowncode15770bytes before localfalsepath exclusions; globalv3 refining20newnormalcalleecontracts (69122). Currentunknownledger remains282intervals63921bytes; proposalsunaccepted. No toolkit issues found.

## Round01 redirect ready — combined review batch

R01-Q01..Q04 ready; exact manifest analysis/redirect/round01-20261204-a/proposal.json proposes27250Code+36624Data=63874 currentlyunknownbytes,0accepted;47residual if all independently accepted. Audits converged with onlyEF98nonreturn outstanding; no live processes. Exact original63921 complement, per-interval proposed split and13localized residual dispositions retained. Ending TheEnd and scriptedboss/form witnessed with documented bounded shortcuts; no natural defeat claim. ROM/state/current-source hashes unchanged; map remains75.62%. Compact handoff analysis/round01-redirect-handoff.md. Independent disassembly must validate/apply proposals, then fresh commentary/final editorial audit. No toolkit changes/issues, archive/publish/delete/cleanup.

## Round02 disassembly active

Input pass-001-disassembly mapSHA58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee; 198239classified/63921unknown. Independent primary review of ready R01-Q01..Q04 manifest active in round02-review. Frontier: bank/stack/selector contracts, exact instruction views, false paths and Data atom boundaries; no annotations applied yet. Reusing saved gameplay evidence including terminal ending; no unchanged replay planned.

## Round02 disassembly complete — pass-002-disassembly, incomplete

ROM classification: 99.98% (262113 / 262160 bytes classified; 47 bytes unknown).

Independent primary review accepted27250Code+36624Data=63874newbytes through497 supported map.annotate calls, allStatic. TotalCode44619,Data86422,Image131072;1380regions. ProvenanceObserved9625,Static252488. Structural roles/physical endpoints/effective bank views and reachability claims were reviewed separately; no new naturalreachability claim. Exact evidence and mechanical reasoning: [independent review](round02-review/structural-review.md), [primary decodes](round02-review/primary.json), [decode audit](round02-review/decode-audit.json), [consumer/boundary facts](round02-review/structure-audit.json), [annotations](round02-review/annotation-results.json), [counts](round02-review/final-counts.json).

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7009 | 1180 | 3 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6510 | 1663 | 19 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5680 | 2506 | 6 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6884 | 1294 | 14 |

Header16Data; all16CHR8KiB banks each8192Image/0Unknown. The47unknown bytes in13physical intervals exactly match retained [residual dispositions](redirect/round01-20261204-a/final-residual.json). No speculativeclassification; current rounded99.98% remains incomplete. ReadyQ01..Q04verified with nonadditive shared63874acceptedbytes and appended histories; originalrejections/handoffs/evidence preserved.

Independent replay of bounded saved audio/geometry parsers reproduced79sounddescriptors,9965nodes,zeroinvalidedges and15stages/41headers/32lists/67shapes/1737bytes. Fresh primary validation confirmed correctedvectorsFF5F/FF84/E173, hardwareMMC3mode0conditionalCHRcontracts, pairedNMIstackreturn, IRQframecontract,26low+2highstageinitializers,9directiondomain,68backgrounddescriptors. All13056newinstructions decode exactly in318ranges/320views; no direct controltoData/Unknown. PositiveDatafrontiers/consumerroles reviewed ratherthan inferred fromlackofexecution. No emulator replay needed: broad saved naturalUSA/artificiallaterlocations/finalbossform/TheEnd scenarios and exactrecipes in scenarios.json already answer the productivegameplay questions. No newgameplaywrites.

map.validate/save/export succeeded; fresh maps/pass-002-disassembly.json and generated/pass-002-disassembly independently verified byte_identical=true in [verification](pass-002-disassembly-verification.json). MapSHAa534ea3e68e51f20215654709f17325300179427791a39b00c349139cc2aaa14; ROMSHA6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e unchanged. Priorcommentary and generatedsource preserved untouched; newclassifiedsource requires commentary then finaleditorialaudit. Initial annotationattempt omitted requiredid and was rejected beforeanymutation; correctedid0calls succeeded, localAPIuseerror nottoolkitdefect. No toolkit issues found; [toolkit report](toolkit-issues.md). Disk28GiBfree; no deletion/cleanup/archive/publication/toolkitedits. Compacthandoff round02-disassembly-handoff.md. This is a completedsinglepass handoff, not terminalmethodexhaustion.

Round02 commentary active: preserved entire prior tree at analysis/round-2/commentary before fresh preparation. Carried 883 exact unchanged classified regions and verified byte-identical. Added 187 mechanical routine/structure units for banks4/5, with new state/branch names and existing RAM aliases. Batch rebuild byte-identical. Current exact pending scaffold frontier: analysis/round02-commentary/remaining.json (289 rows; 14,637 Code bytes, Data/Unknown still pending). Review remaining bank dependencies before completion; final audit reserved for terminal acceptance.

Round02 commentary batch2: all new bank8/9 instructions and affected carried prose inspected. Added70 units (257 new total), including signed surface probes, compact opponent decisions/obstacle phases and special scene callbacks. Fresh byte-identical rebuild. Exact pending frontier analysis/round02-commentary/remaining.json now269 scaffold rows,11,363 Code bytes, with Data/Unknown batch still pending. Phase remains commentary.

Round02 commentary batch3: banks10/12/13 new code and affected carried units reviewed;375 new meaningful units now persisted. Audio/player/script/message mechanics named and commented in source; synthetic-return and compact-slot constraints explicit. Fresh byte-identical rebuild. Exact pending scaffold frontier analysis/round02-commentary/remaining.json:236 rows/5,774 Code bytes, Data/Unknown pending. Remaining banks14/15, changed prose dependencies and final scope verification; no completion/handoff claim.

Round02 commentary batch4: all inserted banks14/15 code inspected and named/commented,478 new units total. All44,619 current Code bytes have mechanical-unit coverage; no pending Code scaffold. Fresh byte-identical verification. Exact pending frontier analysis/round02-commentary/remaining.json:179 Data and13 Unknown intervals. Next complete consumer-backed data/table notes and symbols, specific47-byte structural ambiguity notes and stale carried-prose correction; remain in commentary.

Round02 commentary batch5: all179 new Data and13 Unknown intervals reviewed;76 named consumer-backed data structures plus additional RAM/field/constant symbols. Fresh byte-identical rebuild. All1393 scaffold rows now reviewed, exact remaining range list empty. Concrete remaining consistency frontier: stale carried gap prose, vector/NMI/MMC3/IRQ contract correction and source symbol/location checks, followed by final fresh verify/reading/scope assessment. Phase remains commentary; no success claim yet.

Round02 commentary COMPLETE current-source readability: all44,619 Code/86,422 Data/131,072 Image bytes plus honest47-byte Unknown notes;1393 scaffold rows/880 meaningful units reviewed, no remaining readability ranges/defects. Final fresh byte-identical verification and refreshed reading copy passed. Map/state/input unchanged. Prior tree retained analysis/round-2/commentary. Corrected stale prior prose and actual vector/NMI/IRQ/MMC3 contracts, symbolized supported fields/tables/APIs. Assessment analysis/round02-commentary/readability-assessment.json; final checks final-checks.json; compact handoff analysis/round02-commentary-handoff.md. Classification remains99.98%/incomplete; terminal editorial audit pending, not run. Resume coordinator with commentary handoff; no archive/publication/cleanup/toolkit edit performed.

## Round02 redirect active
Unique attempt analysis/redirect/round02-20261204-a; input pass-002-disassembly, map a534ea3e68e51f20215654709f17325300179427791a39b00c349139cc2aaa14;47 unknown bytes/13 intervals. Readability complete, final editorial pending. Plan and exact complement refresh underway; research only, no map/source changes.

Round02 redirect READY: unique attempt `analysis/redirect/round02-20261204-a`, input pass-002-disassembly/mapSHAa534ea3e68e51f20215654709f17325300179427791a39b00c349139cc2aaa14. Exact47-byte/13interval complement refreshed from internal state and all dispositions reviewed against primary readable consumers/stack/control/bank evidence. Corrected missed IRQ latch reads plus shared routine contracts yield ready R02-Q01/Q02/Q03:17+6Code and7Data =30proposed/0accepted. `proposal.json`, `findings.md`, exact decoded primary artifacts and bounded independent recipes retained. If accepted,17Unknown/10intervals remain; authoritative current coverage unchanged262113/262160(99.98%). R02-Q04 blocked on faithful two-route overlapping instruction representation; grounded NES-001 in toolkit-issues.md, known interior entries/provenance preserved. ROM/map/state/source/constants hashes unchanged (final-checks.json). Saved broad gameplay reused, no new runtime edits. No additional identified promising avenue survives before independent batch validation; not terminalexhaustion. Current-source readability COMPLETE, finaleditorialpending; no final audit/toolkit edit/archive/publication/deletion. Compact handoff `analysis/round02-redirect-handoff.md`. Disk28GiBfree, attempt280KiB/scratch96KiB.

## Round03 disassembly complete — pass-003-disassembly, incomplete

ROM classification: 99.99% (262143 / 262160 bytes classified; 17 bytes unknown).

Independent role review accepted R02-Q01 17Code, Q02 6Code, Q03 7Data through four map.annotate calls, all Static. Total Code44642, Data86429, Image131072; 1384 regions. Provenance Observed9625, Static252518; execution coverage unchanged, no new natural selection asserted. [Review](round03-review/structural-review.md), [fresh primary decode audit](round03-review/decode-audit.json), [annotations](round03-review/annotation-results.json), [counts/exact residual](round03-review/final-counts.json). Field/carry joins, balanced same-mask calls, actual NMI latch readers, independent finite selector domains and exact boundaries reviewed separately from reachability. Existing annotations/views/provenance all preserved.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7009 | 1180 | 3 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6884 | 1301 | 7 |

Header16Data; all16CHR8KiB banks each8192Image/0Unknown.17Unknown bytes/10intervals exactly match [localized dispositions](redirect/round02-20261204-a/residual-if-accepted.json). R02-Q04 remains blocked on NES-001; existing overlapping interior entries remain intact. [Toolkit report](toolkit-issues.md): one missing feature, zero confirmed/suspected bugs; faithful overlapping representation blocks only2bytes. No toolkit edit.

map.validate/save/export succeeded. [Fresh verification](pass-003-disassembly-verification.json) byte_identical=true, mapSHA5cf47332bf3103ad388859b8ac3241fc60cd3208d7bb9d2934cee7bedf1ea2ef; ROMSHA6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e unchanged. Currentmap equals freshcheckpoint map. Broad saved gameplay/later-stage/final-form/TheEnd evidence and reproducible recipes in scenarios.json reused; no useful new question warrants unchanged replay. No new runtime patch. Prior commentary/source/constants preserved unchanged; newly classified source requires commentary and eventual final editorial audit. No commentary preparation, archive, publication, deletion/cleanup or baseline overwrite. Disk28GiBfree, scratch96KiB. This is one completed easy-gain pass, not terminal exhaustion or ROM completion. Compact handoff [round03-disassembly-handoff.md](round03-disassembly-handoff.md).

## Round03 commentary complete

Full current-source readability complete on pass-003-disassembly: 1,394 reviewed rows, 884 reviewed units; carried 880 prior units and integrated all four new atoms with connected old consumer/branch/IRQ dependencies. Prior commentary retained under analysis/round-3/commentary before fresh preparation. Source totals Code44,642/Data86,429/Image131,072; 17 Unknown bytes/10 intervals retain honest notes. Fresh byte-identical verification passed and reading copy refreshed. No current-source readability frontier remains; final editorial audit pending. Compact handoff: [round03-commentary-handoff.md](round03-commentary-handoff.md). No structural/toolkit/map/ROM changes, archive, publication or cleanup.

Round03 redirect active: analysis/redirect/round03-20261204-a; checkpoint pass-003-disassembly, exact internal complement refreshed17bytes/10intervals. Plan/identity/frontier saved; no map/source edits.

Round03 redirect READY: /root/romatlas-batch/6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e/workspace/analysis/redirect/round03-20261204-a/proposal.json; R03-Q01 proposes3StaticCode/0accepted for8A58 motion-tail duplicate. Exact ordered6byte pair in adjacent independently branch-selected same-family routine plus X/motion/ordinary-stack/bank and parameter boundaries corrects prior baretarget rejection. Remaining identified avenues reviewed in findings.md; countercontract failures localized, no data inference from absence/invalidordinarypath alone. Inputpass003/mapSHA5cf47332bf3103ad388859b8ac3241fc60cd3208d7bb9d2934cee7bedf1ea2ef unchanged; current262143classified/17Unknown/10intervals, predicted14/9ifaccepted;2bytesNES001blocked,12other predictedunknown. No new toolkit issues; existingNES001missingfeature remains,0confirmed/suspectedbugs. Broad saved progression reused, no arbitraryruntime/replay. Current-source readability complete, finaleditorialpending. No archive/publication/deletion/toolkit/map/source/ROM edits.

## Round04 disassembly complete — pass-004-disassembly, incomplete

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

R03-Q01 verified:3StaticCode bytes physical35432..35435, CPU8A58..8A5B banks[4,5,14,15]. Fresh both ordered pairs, independent BNE selecting second tail, shared object motion/ordinary stack and exact following array boundary support duplicate motion-tail structure. Actual entry/natural reachability remains unknown; execution coverage unchanged. [Independent review](round04-review/structural-review.md), [fresh decodes](round04-review/decoded.txt), [annotation](round04-review/annotation-results.json), [exact counts/residuals](round04-review/final-counts.json). All prior regions/views/provenance preserved. Totals Code44645, Data86429, Image131072; 1385 regions, Observed9625/Static252521 bytes.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6884 | 1301 | 7 |

Header16Data; each of16CHR8KiB banks8192Image/0Unknown.14Unknown/9intervals match [residual dispositions](redirect/round03-20261204-a/residual-if-accepted.json). Two overlapping80prefix bytes remain blocked by existing NES-001; other12bytes retain structural ambiguity, not representation blockers. [Toolkit report](toolkit-issues.md): one existing missing feature, zero confirmed/suspected bugs, no new issues or toolkit edits.

map.validate/save/export passed; [fresh checkpoint verification](pass-004-disassembly-verification.json) byte_identical=true; mapSHA8b52b0a89c9843f5e77be799f54811b776afff27b0d6f9ea0d45420b948bf1c0. ROM unchanged. Prior commentary/source and constants hash-checked unchanged; commentary now requires new3byte atom and full current-source review, final editorial pending. Broad saved progression including artificial later levels/final forms/TheEnd reviewed and reused; no new useful runtime question, no replay or patch. One bounded disassembly pass complete; no terminal exhaustion decision. Disk28GiBfree/scratch96KiB; no cleanup, archive, publication or baseline overwrite. [Compact handoff](round04-disassembly-handoff.md).

Round04 redirect active: analysis/redirect/round04-20261204-a. Plan/identity/current exact internal complement saved early: 262146 classified,14 Unknown/9intervals,2 representation-blocked+12 structural. Primary-artifact reasoning review underway; no map/source/ROM/toolkit edits.

Round04 redirect READY: analysis/redirect/round04-20261204-a/proposal.json R04-Q01 proposes6StaticCode/0accepted in independently reviewable E316 ending/reboot clause andFFF7 bounded footer resettrampoline. Corrected prior overly specific motion-phrase benchmark; EF98 terminalnonreturn retained, no observed/natural/footer-vectorroute claim. Primary fresh reset/boot/call/terminaldecodes and immutable vectorbounds plus3debugFFF6readers in findings/current-source-proof. Remaining avenues scoped in rejection-review.md; exact current14/9 and predicted8/7 (6structural+2NES001). Existingmap/state/ROM/source hashes unchanged; no toolkit edits/newissues. Broadsavedlaterlevels/finalforms/TheEnd reused, no arbitraryruntime. Currentreadabilitycomplete1394rows885units, finaleditorialpending. Next independentdisassembly, notterminalexhaustion; no archive/publication/deletion.

## Round05 disassembly complete — pass-005-disassembly, incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

R04-Q01 independently verified both subclaims,6 Static Code bytes: E316 physical[123686,123689) ending-call/reboot clause; FFF7 physical[131079,131082) separately bounded footer reset trampoline. Both JMP FF84, banks[12,13,14,15]. Fresh reset/boot review confirms SP reset discards old frame and initializes boot; separate accepted-call/next-entry and debug-scalar/hardware-vector boundaries establish exact claims. Literal tagged reset metadata considered, lacking local format support against combined code constraints. EF98 remains nonreturning; no actual entry, natural reboot or vector route through FFF7 asserted. [Independent review](round05-review/structural-review.md), [fresh primary decode](round05-review/decoded.txt), [annotations](round05-review/annotation-results.json), [exact counts](round05-review/final-counts.json). Prior regions/views/provenance preserved. Code44651/Data86429/Image131072; 1387regions; Observed9625/Static252527.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6890 | 1301 | 1 |

Header16Data;16CHR8KiB banks each8192Image/0Unknown. Remaining8Unknown/7intervals equal [predicted exact complement](redirect/round04-20261204-a/residual-if-accepted.json): six structural ambiguities plus two NES-001 prefixes. Localized [residual rejection review](redirect/round04-20261204-a/rejection-review.md) reused without expanding negative results. Existing interior entries retained. [Toolkit issues](toolkit-issues.md): existing NES-001 missing feature, zero confirmed/suspected bugs, no new issues or toolkit edits.

map.validate/save/export passed, [fresh checkpoint](pass-005-disassembly-verification.json) byte_identical=true, mapSHA 45e75dd788df12c61e82d395cfda7b34851eabb93e4313c9ba5bb008ab256f24. All prior commentary files and ROM hash-checked unchanged. Broad saved later-level/final-form/TheEnd progression reused; connected boot/ending code already classified, no useful changed runtime question, no replay/patch. One bounded pass complete, no terminal exhaustion or ROM completion claim. Prior commentary readability complete but new6bytes require next full current-source commentary; final editorial pending. Disk28GiBfree/scratch96KiB; no deletion/cleanup, archive, publication or baseline overwrite. [Compact handoff](round05-disassembly-handoff.md).

Classification remains INCOMPLETE: 100.00% is rounding of 99.99694842844065%, not completion; 8 bytes remain Unknown.

## Round05 redirect started
Readability complete at pass-005-disassembly. Attempt analysis/redirect/round05-20261204-a; exact refreshed complement in residual.json. Primary-evidence rejection reassessment underway; map/ROM/source unchanged.

## Round05 redirect result
Primary-reassessed all remaining structural claims; exact eight-byte/seven-interval complement unchanged. Formal rejection review: analysis/redirect/round05-20261204-a/rejection-review.md. No positive discriminator or useful revised concrete test survived; six structural bytes remain ambiguous and two NES-001 prefixes representation-blocked. No ready leads, proposed/accepted zero. Terminal incomplete pending coordinator reasoning/primary inspection. Current readability complete; final editorial pending. ROM/map/state/source/toolkit unchanged. No new toolkit issue; existing NES-001 missing feature blocks two bytes.

## Final editorial acceptance complete

Targeted terminal editorial review accepted; commentary/editorial-audit.md records reused credit, concrete alias/branch corrections and five existing-unit linkage repairs caught by the initial audit. Fresh documented audit succeeded: 1394 reviewed rows, 887 unique units / 1669 nested records, editorial_audit=true, byte_identical=true; reading-after.asm refreshed. Current hashes and full inventory checks: final-editorial-checks.json; compact handoff: final-editorial-handoff.md. Classification remains INCOMPLETE, 262152/262160, 8 Unknown/7 intervals (rounded 100.00%); 2 NES-001 blocked bytes remain resumable. No ready research lead. Final output gate: editorial/fidelity passed; coordinator archive-options/document selection and completion accounting remain. No archive/publication/deletion/cleanup/toolkit/map/state edit.

## Coordinator terminal acceptance — justified incomplete

Five sequential rounds completed, followed by primary-evidence coordinator rejection review and targeted final editorial acceptance. Final checkpoint pass-005-disassembly; ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown). Classification INCOMPLETE: rounded percentage, six structurally ambiguous bytes plus two resumable NES-001 representation-blocked prefixes. No ready lead or interrupted useful research frontier remains. `analysis/coordinator-rejection-review.md` records direct inspection of decisive artifacts, scoped counterexamples and alternatives; terminal research stopping is justified on unchanged evidence, not ROM completion.

Final editorial acceptance passed after established-role symbol corrections and five metadata links to existing reviewed units; original audit failure preserved. All1394rows/887unique units reviewed, fresh byte-identical verification and reading refresh in commentary/audit.json/verification.json. Current store/map validation passed with configured binary; original ROM unchanged. Final source/reading/checkpoint identities and complete document accounting are recorded in analysis/completion-audit.json and analysis/archive-document-selection-audit.json. Stale boss-deferred checklist superseded using existing artificial final-form evidence, original entry preserved in history; no natural defeat claimed.

Terminal handoff: analysis/terminal-handoff.md. archive-options.json is document-selection preparation only. No archive, publication, deletion/cleanup or toolkit edit. All prior commentary, checkpoints, plan/result histories and cited evidence remain local; blocked overlap work remains resumable and is not reported as classification success.

## Explicit user-authorized residual fallback — pass-006-manual-fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This classification accounting includes 8 bytes of explicitly authorized Manual generic Data, not newly evidence-backed structural conclusions. Prior 262152 evidence-backed bytes and every existing region/view/provenance remain unchanged. Before mutation, exact internal complement was verified as 8 bytes in 7 intervals, within the user's <=10-byte limit: [67031,67032), [73570,73571), [73667,73668), [77164,77166), [116290,116291), [118013,118014), [123263,123264). User authorized only this complement as generic Data with Manual provenance and unknown meaning. No code/data ambiguity was resolved by new evidence; no semantic role or natural reachability is claimed. Prior six structural ambiguities and two NES-001 overlapping-prefix interpretations remain historically valid, with existing interior entries preserved. NES-001 remains an unfixed missing feature; fallback classification does not repair overlapping-code representation. Reused prior bounded investigation/rejection reviews, without new research or runtime activity.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4681 | 0 |
| 9 | 6527 | 1665 | 0 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1954 | 0 |
| 15 | 6890 | 1302 | 0 |

Totals: Code 44651, Data 86437, Image 131072; provenance Observed 9625, Static 252527, Manual 8. Header16Data and each of16CHR8KiB banks8192Image, zero unknown. Exact before/after counts and annotations: analysis/manual-fallback/before.json, final-counts.json, annotation-results.json. map.validate/save/export passed; fresh pass-006-manual-fallback checkpoint byte_identical=true, mapSHA 51327b49204a66c25660f10413b6c7311855aa98797660724601b9971c68b8d0; current map byte-equals checkpoint map. ROM hash unchanged; all prior regions and prior commentary hash-checked unchanged. No new toolkit issues or edits; existing report analysis/toolkit-issues.md retained.

This pass completes the authorized fallback classification; it does not establish evidence-backed non-code identity for the eight fallback bytes. Prior evidence-only classification remains 262152/262160. New fallback source requires a separate commentary/readability review and editorial acceptance before final completion accounting. Separate commentary was not performed. All prior history/checkpoints retained; no archive, publication, deletion or cleanup. Disk checked before work:28GiB free; scratch96KiB. Compact next-phase handoff: analysis/manual-fallback-handoff.md.

## Pass-006 manual-fallback commentary and final editorial acceptance

Complete current-source readability and authorized targeted editorial acceptance passed. Entire prior commentary preserved at analysis/round-6/commentary before fresh preparation; current frozen baseline matches pass-006-manual-fallback map/state. Carried all 1394 reviewed rows/887 unique units/1669 nested records; seven Manual fallback rows reconciled and 1387 unchanged rows retained. Source edits are comments only, with noncomment lines and source line numbers unchanged. All fallback notes state explicit user authorization, unknown meaning and no structural proof; prior alternatives and both interior TAY/LDY Code entries preserved. Three stale unknown-gap comments corrected to semantic uncertainty. No remaining readability/editorial frontier.

Fresh documented audit PASSED (byte_identical=true, editorial_audit=true), with fresh verification and refreshed reading copy. MapSHA51327b49204a66c25660f10413b6c7311855aa98797660724601b9971c68b8d0. ROM unchanged; full current hashes/checks in analysis/round06-commentary/final-checks.json. Classification accounting 262160/262160, zero Unknown; separately 262152 evidence-backed bytes plus8Manual fallback bytes, not newly supported structural conclusions. NES-001 remains unfixed; no new toolkit findings or edits. No archive/publication/deletion/cleanup. Coordinator completion/document accounting remains. Compact handoff: analysis/manual-fallback-commentary-handoff.md.

## Final coordinator acceptance — explicit batch fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Eight Manual generic Data bytes remain separately identified from the prior 262152 evidence-backed bytes. Exact authorized ranges, unresolved alternatives and explicit user exception are retained in manual-fallback/conclusions.md and manual-fallback-final-handoff.md. No structural proof invented; NES-001 remains unfixed and resumable.

Separate sequential disassembly and commentary workers completed. Current map/state/frozen commentary baseline/checkpoint all match; original ROM unchanged. Full current-source readability (1394 rows, 887 unique units, 1669 nested records), targeted editorial judgment, independent changed-note review and strict documented audit passed with fresh byte-identical verification and refreshed reading copy. Prior commentary and coordinator audits preserved.

Inspected archive.py document-selection contract; archive-options.json selects final fallback record/conclusions/handoffs, and every extra analysis/commentary Markdown is selected or explicitly omitted as duplicate instructions. Zero unrecognized. Requirement-by-requirement completion audit: completion-audit.json. Final handoff: manual-fallback-final-handoff.md. No archive, cleanup/deletion, publication or toolkit edit. Prior research and progression evidence retained; no residual research resumed.
