# Disassembly progress

Round 1 disassembly in progress. Raw baseline established and byte-identical: [verification](baseline-verification.json), [map](../maps/baseline.json), generated/baseline. This is fidelity only, not classification.

Configured binary /root/romatlas/target/release/romatlas; mapper 2, 131088 physical bytes. Initial vectors NMI=$C0F0, reset/IRQ=$C008, effective PRG banks [0,1,14,15]. Static discovery saved in [round-001/static-initial.json](round-001/static-initial.json); candidates not yet committed. Live server bridge scratch/server2.py is running. Trace enabled capacity 5000. First frame request reached frame 34 / CPU cycles 1033637 before timeout; title framebuffer still black. Continuing bounded startup/gameplay. No blocker.

Startup batch accepted 2688 unique code bytes in 47 regions from 1572 contextual candidates / 1314 unique starts. No discovery diagnostics; initial reset/NMI static graph plus observed title/input roots. Saved analysis/state.json and maps/current.json. Title reached at frame 214; Start two frames plus release90 and second held20 produced intro blanking; continuing startup with trace disabled during long wait, then bounded traced mechanics. Game identified Ghosts 'n Goblins. [gameplay.md](gameplay.md) records sources and actionable RAM/menu hypotheses. No toolkit findings so far; documented tracing overhead is not itself a defect.

Data batch: inspected uniform runs, exact change/bank endpoints and neighboring bytes, checked classified-code conflicts; accepted 72 generic non-code runs (16755 bytes) plus 16-byte iNES header and six vector bytes. Consumer/semantic labels remain unresolved and are not asserted. Evidence [uniform-inspection.json](round-001/uniform-inspection.json). Current total 19465 bytes structurally classified. NES-001 input schema mismatch logged in [toolkit-issues.md](toolkit-issues.md), workaround buttons array. RAM-assisted stage menu experiment in progress, with title.snapshot preserved and exact A7/A6 edits recorded in forthcoming scenarios.

Gameplay correction: STAGE1A/1B text was selector UI, not active play. Additional Start4/release180 from stage1.snapshot reaches active graveyard (stage1-play.ppm). Traced20 frames right/a/b then release. Broad stage sweep AC=[4,8,13] running with restored selector and bounded180-frame waits plus20-frame mechanics, recipes persisted in scenarios.json before execution.

Gameplay batch accepted another 4265 code bytes (262 regions) from 4917 contextual candidates / 3201 unique starts. Total code6953, data16777, classified23730. [gameplay-discovery-0.json](round-001/gameplay-discovery-0.json) through page4000 contain bounded graph/evidence. Active later environments AC4, AC8, AC13 confirmed; AC13 throne room includes final boss. These are RAM-assisted artificial scenarios, not proof of natural progression. [stage-sweep.json](round-001/stage-sweep.json). Ending transition BF=1 experiment in progress. Full trace aggregate drops reviewed separately from detail drops.

Resume within same disassembly pass: supplemental AC11 stage active ladder area captured; live bridge response ceased during subsequent mechanics (cause not established, not attributed to toolkit). Saved map retained23730 bytes; new serve process map.load and emulator.start, imported stage1.snapshot (snapshot.import adopts state directly; name argument does not rename snapshot). Capturing stage12 loading path and active mechanics before final discovery/verification. No baseline repeat. Prior runtime aggregate summary remains stage-sweep-summary.json; fresh capture explicitly separate.


## Round 001 disassembly complete; ROM incomplete

ROM classification: 18.92% (24796 / 131088 bytes classified; 106292 bytes unknown).

Classified code 8019 bytes; data16777 bytes (including header16). 521 internal regions; annotations preserve evidence/provenance and explicit code execution views. Static versus Observed code are counted independently of execution coverage. A raw baseline export is not included in classification. Exact complement: [unknown ranges](round-001/unknown-ranges.json); [counts](round-001/classification-counts.json).

| 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 8192 |
| 1 | 0 | 2992 | 2992 | 5200 |
| 2 | 0 | 4118 | 4118 | 4074 |
| 3 | 0 | 1920 | 1920 | 6272 |
| 4 | 355 | 3883 | 4238 | 3954 |
| 5 | 0 | 1823 | 1823 | 6369 |
| 6 | 923 | 128 | 1051 | 7141 |
| 7 | 0 | 1112 | 1112 | 7080 |
| 8 | 546 | 0 | 546 | 7646 |
| 9 | 243 | 0 | 243 | 7949 |
| 10 | 0 | 203 | 203 | 7989 |
| 11 | 0 | 544 | 544 | 7648 |
| 12 | 0 | 0 | 0 | 8192 |
| 13 | 0 | 0 | 0 | 8192 |
| 14 | 3340 | 32 | 3372 | 4820 |
| 15 | 2612 | 6 | 2618 | 5574 |

Header outside the banks:16 classified data bytes. Structural classification complete only for these accepted slices; remaining ambiguity includes large mixed code/data banks. No whole-game/source-readability completion claim.

Verification: map.validate success, map.save analysis/state.json, map.export maps/current.json; `python3 run.py checkpoint pass-001` succeeds byte-identically. Frozen map maps/pass-001.json; generated/pass-001; [verification](pass-001-verification.json). Map SHA256 a2ed4674b7f73b6cc3be75f49928de7eef6b0ae800789b69323160a465091b4a. ROM SHA256 still fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08.

Gameplay: ordinary unpatched title; RAM-assisted representative graveyard, stone-platform, blue-cavern, stage5/6 ladder environments and final throne-room boss. Recipes, presses/releases, snapshots and milestone caveats in scenarios.json. Stage11 mechanics interrupted before durable result; stage12 loading40 plus active up/B15 captured in fresh session. BF-only ending shortcut failed; ending/credits unvisited. Later/boss visits do not establish natural reachability. No unsupported register-entry patches used.

Execution coverage is separate: old session stage-sweep-summary.json reports3328 unique physical instruction starts,5781 contextual roots, aggregate_dropped0. Detail capacity0 intentionally drops event detail; bounded aggregates remain. Fresh session reload-summary.json is separate, not summed as unique whole-run coverage. Maps preserve already classified evidence across restart. Supplemental bridge response interruption has unknown cause; not asserted as toolkit failure.

Phase stopping: startup, selector/loading and representative gameplay provided accepted easy gains. Remaining dispatch pointers, early-bank non-code boundaries/consumers and final completion contract need focused redirect investigation (leads.json). This is an easy-gain handoff, not terminal exhaustion or a rejection audit. No ready input leads existed at pass start. R1-STAGE-MENU verified; R1-ENDING BF-only test negative and remaining contract blocked; R1-DISPATCH and R1-DATA-CONSUMERS pending with concrete methods.

Toolkit: one confirmed parameter-validation/documentation mismatch NES-001, no suspected bugs or missing-feature entries; workaround complete buttons array, no blocker. [toolkit-issues.md](toolkit-issues.md). No toolkit edits, ROM edits, publication, archive, cleanup or deletion of durable artifacts.

Accounting clarification: all8019 code bytes have Static provenance (Observed0). Runtime accepted opcode-fetch aggregates and effective successor contexts support discovery, but NES discovery candidates expose Static/execution_coverage=false. Actual runtime evidence remains separately recorded: fresh reload-summary2208 physical instruction starts/2783 contextual roots, old summary3328/5781, with overlap unknown. Do not sum them. Final compact handoff: [round-001-disassembly.md](handoffs/round-001-disassembly.md).

## Round 001 commentary complete; ROM incomplete

Full current-source readability gate fulfilled across all8019 Code +16777 Data bytes, with honest notes on all106292 unknown bytes. Commentary/source/game.asm now explains3849 classified instructions across147 contiguous code runs with270 semantic units and561 descriptive routine/branch labels, consistent hardware/object/camera/audio symbols and sound-field constants. All733 full-ROM scaffold entries reviewed. Semantic uncertainties remain explicit; they are not skipped readability work or new classification. Final editorial/archive audit remains pending, as distinct from this phase.

Fresh commentary verification: ok and byte_identical; [verification](../commentary/verification.json), source SHA256 d61314997dd1cbd6691e045fe3859e7c9c6956c3113c993d78ae9129c54b5feb. [Reading copy](../commentary/reading-after.asm) refreshed after final verification. Source, frozen before baseline, local assets and review retained. maps/current.json, maps/pass-001.json, commentary/baseline.json, analysis/state.json and commentary/phase1-state.json all retain hash a2ed4674b7f73b6cc3be75f49928de7eef6b0ae800789b69323160a465091b4a. Input unchanged. No map or toolkit edits.

Examples: reset/NMI video/audio/controller pipeline, task stack switching, stage gates/indirect event records, OAM sprite packing, projectile initialization, camera240-pixel vertical pages, map metatile probes, sound-channel record formats and object overlap bounds. [Scope and source locations](../commentary/progress.md); [uncertainties](../commentary/uncertainties.md); [compact handoff](handoffs/round-001-commentary.md). No remaining current-source readability gaps. Existing structural leads remain for redirect, especially event/behavior selector contracts and RAM81 before BF; no speculative annotations. Toolkit report unchanged: NES-001 confirmed, zero new issues, no blocker. No archive/publication/cleanup/deletion.

## Round001 redirect active — attempt round-001-a
Read current-source commentary gate and evidence policy. Immutable contract investigation in [plan](redirect/round-001-a/plan.md); no state/map/source edits. Valid14-section event record lists in [records](redirect/round-001-a/event-records.json) terminate at $80; wrong bank/section exploratory combinations excluded. Event dispatch table D5FB..D66C and connected spawn/formation handlers now have concrete finite-domain/consumer evidence; classification remains proposed only. Title and stage pattern copy contracts independently bound selector0 first8KiB and selector6 full16KiB. Continuing behavior handlers, resource boundaries and changed completion-gate method before combined handoff. Current checkpoint/counts unchanged24796 classified/106292 unknown. Free22GiB, scratch440KiB; no cleanup/deletion.
Redirect checkpoint: artificial ending now visually confirmed, [capture](redirect/round-001-a/ending-finish.ppm), after discovered0717 stage-task gate plus81=0/AA=1/BF=1 patch from saved final-room snapshot. Earlier revised no0717 test failed and is retained. [Plan](redirect/round-001-a/plan.md) records changed premise, precise frontier and connected actor investigation. Formation states21..29 and weapon35..39 inspected along with all concrete event-selected actor roots. Research-only bounded contract graph4864 contextual starts; not accepted classification and preservation summaries remain reviewable. Continuing local helper/secondary-table boundary checks.

## Round001 redirect complete — combined proposals ready
Attempt [round-001-a](redirect/round-001-a/result.md) produced45933 proposed new Data +11281 Code=57214 distinct bytes; accepted counts/map/state/source unchanged24796 classified/106292 unknown. Exact [proposals](redirect/round-001-a/proposals.json), [audit](redirect/round-001-a/audit.json), [complement ledger](redirect/round-001-a/unknown-ledger.json). Dispatch/event/formation/projectile/boss/constructor paths followed coherently; final graph5639 contexts/5291 physical starts, no budget frontier or instruction/data conflict.85 ordinary helper preservation contracts independently checked; deliberate sound/tile selector internals stop with explicit changed-bank requirements. Stage resource continuation proves selector5 object-pattern16128 bytes in addition to title8192 and selector6 background16384.
Artificial happy ending visually visited atframe941 via source-understood0717 gate and second-loop patch; earlier BF-only and no0717 failures retained. Checklist and leads updated; no natural route/credits claim. Final secondary-table review resolves186 additional bytes using independently bounded indices. [Compact handoff](handoffs/round-001-redirect.md) returns combined batch to disassembly for independent acceptance, then full-current-source commentary. No terminal exhaustion. Input/map/state/source hashes unchanged; existing fidelity checks retained. No new toolkit issues beyond NES-001 workaround, no blocker; free22GiB/scratch<1MiB. No cleanup/deletion/archive/publication/toolkit edits.
Redirect reopened in same attempt after coordinator review: provisional handoff's deferred sound/header and tile consumers have actionable changed-bank contexts already established by wrappers/14-section domain. Continuing directly with audio8383 banks6/7 and known-level map/layout consumers; no empty workflow cycle, no classification changes. Earlier proposals/evidence retained.
Reopened redirect checkpoint: audio graph complete670 instructions/1206 bytes in banks6/7, no stops;40*12 header and packed sound/config block bounded before level directory9F80. New [map constraint evidence](redirect/round-001-a/map-data-inspection.json): screen stride240, directory maxIDs34/31/27 produce exact independently encoded metatile starts in allthree level banks; each has256 quads/256 attributes. This adds concrete proposals beyond provisional batch; auditing exact union next. No map/state/source/ROM edits or terminal claim.
Redirect task/sprite checkpoint: [sprite inspection](redirect/round-001-a/sprite-data-inspection.json) establishes256 layout pointers (ID255 RAM06D6), bounded component records/offset dictionaries/attribute streams across full6877-byte container81EB..9CC8; spare10+46 bytes separately inspected as same non-code pair formats. Task stack/RTS contracts expose seven realtask roots; task graph1 has2731 contexts/1093 physical starts,145 new helper/context summaries. CB66/C971/CB96 changebank1 rather than preserve; C2FA no-return task stop. Continuing those explicit bank effects before combined audit; no classification changes.
Expanded provisional audit currently97529 proposed new bytes,8763 unproposed (taskgraph2), no code/data/interior conflicts; hashes unchanged. Later taskgraph3 reaches6520 contexts/2496 physical starts; packaging will refresh after closure. Primary CB66 font helper selects0 and restoresC8, conditional preservation requires entrybank=C8; corrected earlier bank1 draft. CE71 scene constructs actors51/52; actor52 statically plays sound39, supporting40-header upper selector. Following these concrete initializer/effect continuations next, no exhaustive residual sweep.
Taskgraph4 checkpoint9457 contexts/3755 physical starts, no budget frontier; new actor34/51/52, endingbank1 helper roots and periodic bank2 module included. Conditional bank effects CF73->6/CFB0->group-level/CE71->identity-or1/CD8E->identity-or2 are explicit. Final task fixed-bank views will leave lowerbanks unresolved where Yield/temporary-bank state is not independently restored; CB66 preservation strictly requires currentselector=C8. Containers' physical bounds derive separate explicit selectors/copy contracts. Continuing exposed ordinary helpers, periodic-produced actors, actor33 transformation table and text payload endpoints before refreshed audit.
Latest audit100352 proposed new bytes/5940 unproposed unknown, accepted counts unchanged. Helper6 has235 local control/stack-safe context reports; lower-window summaries require bank-qualified keys and task-yield summaries retain C8 preconditions. Constructor evidence exposes connected child actor IDs3,18,40..44,46..49,53 plus actor33->4 transformation; these next handler roots are being followed instead of handing off their already known constructors prematurely. Final fixed-bank task views will use unresolved lowerbanks when not independently restored.
Taskgraph6 now13006 contexts/6041 physical starts, no budget frontier; bank-qualified lower helper trust enforced. Pattern atlas inspection confirms five tile-aligned selector0 gaps1424 bytes as generic non-code raster data; math consumers independently bound direction lookup256 bytes plus16 signed coefficient records64 bytes. Focused dispatcher return-contract audit running; remaining finite ordinary helper frontiers and conservative fixed-bank export will precede final combined handoff.
Taskgraph7=13652 contexts/6549 physical starts, queue0. All229 finite dispatcher return-contract checks pass under stated object/index/record/bank preconditions, not natural-selection/termination claims. Audit104331 proposed new bytes,1961 unproposed, conflicts0, accepted counts/hashes unchanged. Final bounded consumer-array inspection (48 actual referenced bases, grouped by structures) precedes conservative fixed-bank export and refreshed combined handoff. No remaining runtime/handler frontier; isolatedRTS ambiguity explicitly retained.
Final data review found coherent periodic/actor/camera/ending byte structures and separated E2EA animation code from E307 lookup; no blanketData fallback. Corrected an overbroad no-return premise from primary bytes: stage-taskC8C4 callsD01D and D489 canRTS, so caller continuation must resume with unresolved lowerbanks rather than be discarded. Applying correction before final conservative graph/audit. Existing classifications/source/ROM unchanged.

## Round 001 redirect finalized — expanded batch ready

Final [handoff](handoffs/round-001-redirect.md) and [expanded result](redirect/round-001-a/result-expanded.md) return **106,291 proposed new bytes (87,418 Data + 18,873 Code)** to independent disassembly. Accepted checkpoint remains **24,796 classified / 106,292 unknown**; all hashes unchanged. Final audit has zero instruction/data conflicts. Task export leaves unproved lower banks null, preserves research contexts separately, and retains bank-qualified lower code roots. All 229 dispatcher contracts and the three actual-bank ending callees pass their stated local control/stack checks. Corrected D01D return handling closes outer lives logic without inventing a return bank.

The single unproposed byte is physical008380/CPU8370 in selector2: a standalone RTS versus palette-pool boundary remains materially ambiguous. [Primary review](redirect/round-001-a/residual-08380-review.md) localizes that uncertainty; no arbitrary PC execution or invalid section patch would discriminate intended structure. This is a productive combined proposal handoff, not terminal workflow exhaustion or ROM completion. No unfinished productive frontier remains in the attempt. Next disassembly must independently accept structure, verify a new checkpoint, and trigger full new-source commentary.

Artificial happy ending and prior negative tests remain in scenarios; no natural-route/credits claim. Leads retain original history and expanded outcomes. Input map/state/source remain unchanged, final editorial audit pending. Existing NES-001 workaround only, no new issue/blocker; free22GiB/scratch448KiB. No toolkit edits, cleanup/deletion, archive or publication.

## Round 002 disassembly active — independent review
Input pass-001 restored; annotations not yet applied. Bounded review [review.py](round-002/review.py) freshly decodes final graph views, checks physical aliases, instruction interiors, conflicts and independent ROM-encoded level endpoints before producing an exact annotation plan. Consumer/stack/root and final conservative bank contracts reviewed; raster atlas inspected. One independent correction found: broad additional_code EA73..EB2F includes physical1EB3F byte01 after the actual RTS at1EB3E. Graph correctly excludes it; narrow the Code claim and accept this single prefix as generic non-code adjoining the known stride table (two-byte opcode cannot fit before data). This is not a new runtime experiment. Re-running bounded review to identify any other boundary discrepancies; $008380 remains unknown. Current accepted counts remain24796/106292 until review and annotation finish. Maintained commentary and ROM hashes unchanged. Free22GiB/scratch448KiB; no deletion.

## Round 002 disassembly complete; ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unrounded 99.99923715366776%; rounded 100.00% does not establish completion. Total Code 26,891 and Data 104,196 (including the 16-byte header), in 896 regions. Independently accepted 106,291 new bytes: 18,872 Code + 87,419 Data, all Static. All 521 pass-001 regions and their evidence remain unchanged. See [counts](round-002/classification-counts.json), [exact complement](round-002/unknown-ranges.json), [independent review](round-002/review.md), [fresh checks](round-002/independent-review.json) and [exact accepted annotations](round-002/annotation-plan.json).

| Physical 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 950 | 7242 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 1123 | 7068 | 8191 | 1 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1206 | 6986 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 1177 | 7015 | 8192 | 0 |
| 9 | 7728 | 464 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 7205 | 987 | 8192 | 0 |
| 15 | 7502 | 690 | 8192 | 0 |

Header outside banks: 16 Data bytes. Fresh decoding checked 12,934 distinct graph views; 11,724 starts include separately decoded additional spans and existing instructions. These consistency checks supplement the independent root/stack/bank/consumer review; candidate decoding alone does not establish Code. New fixed-bank views use [null,null,14,15]; lower code has explicit paired effective banks and CPU aliases. No new Observed classification or natural-selection claim.

One correction: additional_code EA73..EB2F overran the attribute-helper RTS by one byte. Reject Code for physical1EB3F=$01, and accept generic table-prefix Data bounded by RTS1EB3E and known Data1EB40; its original field is unresolved. The final graph already excludes it. Other weak generic slices were reviewed against actual neighboring boundaries and patterns. Historical proposals remain unchanged.

R1-DISPATCH and R1-DATA-CONSUMERS are verified for the supported connected batch. R1-ENDING saved artificial happy-ending observation was reused; representative later stages, final boss and ending recipes remain in scenarios.json. No unchanged startup replay or new runtime was necessary. Natural ending and separate credits remain unproved. R1-STAGE-MENU history preserved.

Exact remaining unknown: physical008380 (33664), length1, value60, CPU8370, banks[4,5,14,15]. Isolated RTS versus palette-pool boundary remains unresolved. Inactive-pointer counterexample and lack of an independent entry/body contract establish neither role; forced PC or inactive section would only demonstrate mechanics. [Residual review](redirect/round-001-a/residual-08380-review.md) remains valid. An additional structural constraint is needed; no concrete productive runtime frontier is known. This is single-pass stopping, not terminal whole-workflow or editorial completion.

Verification: map.validate succeeded, state saved to analysis/state.json, and portable map exported to maps/current.json. Fresh `python3 run.py checkpoint pass-002` validates, generates and rebuilds byte-identically: [report](pass-002-verification.json), maps/pass-002.json and generated/pass-002. Map/state SHA256 `c201acecbfa34233f163e245301b4c6b9c53b7d9fbf027bf9f1c6c5cdc69423e`. ROM SHA256 remains `fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08`. Maintained commentary/source/game.asm remains `d61314997dd1cbd6691e045fe3859e7c9c6956c3113c993d78ae9129c54b5feb`; newly generated source is separate.

Phase/frontier: this disassembly pass is fulfilled. Full current-source commentary is required next, including event80 return wording, 240-byte screen stride and the1EB3F correction. Previous source commentary covers pass-001 only; final editorial audit remains pending. Existing confirmed NES-001 buttons-array workaround only, no new toolkit issue or blocker ([report](toolkit-issues.md)). No toolkit edits, ROM edits, archive, cleanup/deletion, publication or commit. Free22GiB; scratch448KiB. [Compact handoff](handoffs/round-002-disassembly.md).

Round002 commentary ACTIVE: full prior commentary preserved at analysis/round-002/commentary-pass-001; fresh pass002 baseline prepared. Carried3849 prior instruction edits by physical identity, verified byte-identically. Ending/periodic-spawn new-code batches and complete data-boundary/format note batch applied; current source hash1ddebf26cbe0ec983281bef7c8da7390b1bb43220fb40e6633602983594abb0d verified. Detailed exact frontier commentary/progress.md. Expanded sound/actor/fixed-bank code, stale-continuation prose, naming and review migration remain pending. No commentary handoff/completion claimed; final editorial audit stays pending.

Round002 commentary context continuation checkpoint(INCOMPLETE):3849 prior instructions carried,1175 new semantically edited,7076 new pending.337 meaningful units retained/migrated with refreshed source locations;32 carried dependency units pending. Exact frontier analysis/round-002/commentary-frontier.json; next physical011FD3 CPU9FC3, remaining actors then expanded fixed-bank code, plus data naming/linkage and consistency. Fresh byte-identical source941fa5302e205699027d3784bb6a86a4b83e956de01b44f21748af884fb1efe5; supported reading copy refreshed. Resume same commentary phase, no redirect/full gate/final editorial acceptance claimed.

## Round002 continuation: fixed-bank session, scene and events

Same commentary phase remains incomplete. Batches12..14 add51 meaningful units covering physical01C8CE..01CBCD, introduction/selector and stage initialization expansions through01D27E, section progression/completion and event spawning/pause/score-glyph setup through01D90B. Preserved valid carried units; reconciled the blank-row, repeat-sound and stage-event dependencies plus stale partial-boundary prose in directly affected scene/transition consumers. Frontier now519 units,2589 new instructions pending,23 prior dependency units pending; next physical01D90C. Data operand linkage and final source consistency scope still pending.

Precision checks preserve overwritten event timer writes and empty-slot participation in the nine-piece capacity test. Fixed a new helper alias substitution that mistook bank-one CPU$8450 for fixed-bank CPU$C450; restored the correct banked numeric call and prevented that conversion for new batches. This mismatch was caught by verification, then corrected. Latest verification ok=true,byte_identical=true, source8587028ab8dab9ee8f59e9a072b122ba1e6f96001f20fcf59d9b008b327f7952. Final editorial audit remains pending. No phase-completion claim.

## Round002 current-source commentary completed

Current-source readability is complete across all12100 classified instructions:3849 valid carried instructions and8251 expanded instructions. There are658 meaningful code units plus203 named Data structures, with all897 scaffold entries reviewed. All292 Data blocks were assessed;203 received storage-specific symbols,80 exact-start and69 interior operand links. Honest generic/uniform fallback notes remain for unresolved consumers. All prior dependency work is reconciled and source locations/extended unit boundaries refreshed.

Batches12..22 completed fixed-bank session/player turns, title/stage introduction, map loading, events and spawning, score/bonus arithmetic, movement/actions/reaction/death, terrain/PPU streaming, collision/contact and late actor state machines. Final consistency work linked226 additional supported code targets and206 understood RAM operands. Eleven surviving misleading actor sprite-scratch aliases were restored to numeric shared scratch. Concrete stale partial-path prose and score-trampoline interpretations were corrected; stable old prose was retained.

Fresh final verification passed ok=true,byte_identical=true, sourceSHA256c61c39843dc50654c9f778c71a5542ab1a3a58d9c7ffe0bfff27553c79749681. The supported commentary.py read refreshed reading-after.asm. Map/state/frozen baselines remain c201acecbfa34233f163e245301b4c6b9c53b7d9fbf027bf9f1c6c5cdc69423e and input ROM remains unchanged. Scope evidence is in analysis/round-002/commentary-scope-assessment.json and commentary-data-assessment.json.

Original identities of several actors/actions and some generic Data consumers remain uncertain; source explains their mechanical contracts. The player panel counter loop reloads its value before each subtraction, so counters at least ten do not terminate that loop; ordinary small counters avoid it. No hardware/game compatibility claim follows. Classification remains131087/131088 with unknown byte008380; this readability gate does not establish whole-ROM classification. Final editorial/archive audit remains pending and was not invoked. No ROM/map/toolkit edits, publication, archive, cleanup or commit occurred.

## Round002 redirect completed — incomplete; coordinator terminal review pending

Attempt [round-002-a](redirect/round-002-a/result.md) proposes0/accepts0 bytes; exact immutable-map complement independently reconstructed131087classified/1unknown (physical008380=$60, CPU8370 banks4/5/14/15). [Primary-backed compact rejection review](redirect/round-002-a/rejection-review.md) reuses sound localized reasoning and considers competing Code/Data interpretations, without reachability prerequisites or unchanged mechanics replays. Coordinator must independently inspect; ROM remains incomplete and final editorial acceptance pending.

New productive continuation completed: initialized ending's actual eight-mask inputs advanced0..8; supported timer-only shortcut then reaches visible extra credits.619 fetched physical starts, aggregate_dropped0, all already classified; artificial route only. [Credits summary](redirect/round-002-a/credits-summary.json); scenarios and R1-ENDING history updated, prior timing failures retained. Source opportunity scan and editorial stale-note referrals in result/handoff. No remaining supported actionable structural avenue after current evidence review.

ROM/map/state/source hashes unchanged in verification-hashes.json; existing byte-identical checks remain valid. No toolkit/source/map edits, archive/deletion/publication/commit. Existing NES-001 workaround only, no new issue/blocker. Free22GiB/scratch2.1MiB. [Compact handoff](handoffs/round-002-redirect.md).

## Final editorial acceptance

Accepted final targeted editorial review with valid round002 full-source credit: all12100 instructions,292 Data blocks,897 physical entries and861 meaningful units (658 Code/203 Data). Corrected four stale scope/path/RTS comments and affected summaries; source line count unchanged. Verified APU-pointer literal zero and reused resolved shared-scratch/bank-alias consistency work. Added287 bounded continuation inventory records from actual physically covering reviewed units, giving1148 records without claiming new routines. Normalized2045 source locations to audit-relative game.asm paths and removed obsolete pending-assessment wording. Independent interval-union check confirms every Code scaffold byte covered by primary meaningful units.

Supported commentary.py audit now passes ok=true,byte_identical=true,editorial_audit=true with897 reviewed regions/1148 records; fresh rebuild and reading refresh succeeded. Source SHA256 cbcd29c52966e088dceeb91430d421735575c8ee1c3f72b8e0110be92da189b7. ROM unchanged fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08; map/state unchanged c201acecbfa34233f163e245301b4c6b9c53b7d9fbf027bf9f1c6c5cdc69423e. Detailed review: commentary/editorial-audit.md; exact hashes/results: analysis/coordinator/final-editorial-results.json.

Terminal incomplete remains justified, not blocked:131087/131088 classified,unknown008380. Original actor identities and generic Data consumers may remain unresolved; mechanical explanations and accepted boundaries stand. No ROM/map/toolkit edits, archive execution, cleanup, publication or commit. Coordinator retains archive-options selection and orchestration acceptance.

## Coordinator terminal handoff — workflow complete, ROM incomplete

The coordinator inspected and accepted round002's primary-backed rejection review, confirmed artificial credits evidence, and completed final editorial acceptance. Current source, reading copy, review inventory and byte-identical audit match their final identities. Primary meaningful-unit coverage has no Code-byte gaps. Final artifacts and documented limits are linked in [final-handoff.md](final-handoff.md) and [completion audit](coordinator/completion-audit.md).

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

This is rounded (unrounded99.99923715366776%), not whole-ROM completion. Physical008380 remains ambiguous; no active research is blocked or interrupted and no useful current discriminating method remains. New structural evidence may reopen it. Commentary/editorial acceptance is complete. archive-options.json is prepared with explicit document selections/omissions; no archive, cleanup, deletion, publication or commit has occurred. The orchestration objective can complete while ROM classification remains incomplete.

## User-directed residual fallback — disassembly complete, commentary next

Explicit user authorization permits remaining complement of at most ten bytes to become generic Data with unknown meaning. Independently reconstructed complement was exactly physical008380 (33664), length1, value60, CPU8370 banks[4,5,14,15]; threshold satisfied. Added only region897 Data/Manual using supported NES map.annotate. All896 previous regions preserved exactly. This is a user-directed fallback, not newly proven code-versus-data role: empty RTS versus palette-adjacent byte remains ambiguous; valid palette extent stops before it, inactive pointers do not prove extension, and following FF uniformity does not classify this prefix. Prior sound rejection reasoning is retained unchanged.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Totals26891Code/104197Data include one Manual fallback byte; prior evidence-backed total131087 remains explicitly distinguished. Every PRG bank8192classified/0unknown; bank4 now1123Code/7069Data. Header16Data. Exact counts/hashes and prior complement in [fallback artifacts](user-fallback-disassembly/classification-counts.json). Current state/current portable map/frozen checkpoint SHA2568de3c0b7712e971dcfb5d472cb57e0b029f6f69abbd1a79c7b33a58f3cbe2201. Output checkpoint **pass-004-user-fallback** validates and rebuilds byte-identically ([verification](pass-004-user-fallback-verification.json)). Historical pass003 was inadvertently created before successful annotation and retains old map; not current output. Rejected API schema attempts caused no persisted edits; actual NES Entry schema inspected read-only.

Input checkpoint pass002; output pass004; no research leads consumed/produced. User-directed scope supersedes ordinary evidence gate only for this residual. No gameplay replay, commentary work or redirect was performed. Current commentary source hash remainscbcd29c52966e088dceeb91430d421735575c8ee1c3f72b8e0110be92da189b7; next separate commentary phase must reconcile one new Data region/map identity, reusing valid review. Retained final conclusions: [compact handoff](user-fallback-disassembly/handoff.md), with prior ambiguity/authorization and links. ExistingNES-001 only, no new confirmed toolkit findings ([report](toolkit-issues.md)). ROM unchanged; no toolkit edits/archive/deletion/publication/commit. Free22GiB.

## Round003 fallback final editorial acceptance

Separate final worker independently reviewed changed fallback comments/provenance and metadata scope, reusing valid prior full-source review. All1148 unit records are unchanged;861 primary meaningful units cover every Code byte with no interval gaps. All897 scaffold entries reviewed and131088 physical bytes reconciled. Current map/state/pass004/generated mapping/frozen commentary baselines match8de3c0b7712e971dcfb5d472cb57e0b029f6f69abbd1a79c7b33a58f3cbe2201. Marked new-map editorial audit reviewed; no source edit needed.

Supported strict commentary.py audit passes ok=true,byte_identical=true,editorial_audit=true; fresh rebuild and reading copy succeeded. ROM unchangedfbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08; source59d065fec0793bfbc181ff9202f5cb19afab9bff33648f4f582729c5605de9b7. Classification100.00% (131088/131088;0unknown), including one explicitly user-directed Manual fallback with unknown meaning/unproven structural role. No research or archive/delete/publish/toolkit actions. Authoritative [acceptance handoff](round-003/final-acceptance-handoff.md) and hashes/results; coordinator owns final conclusions.

## Coordinator final continuation acceptance

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Independent final current-hash, exact-complement, prior-region-preservation and archive editorial-status checks pass. One byte physical33664 length1 remains a user-directed Manual Data fallback with unknown meaning and unproven role;131087 bytes retain prior proven classification. Sequential commentary and final strict audit/rebuild pass; final conclusions now lead with this outcome while retaining the full historical terminal-incomplete handoff. Archive document selection and completion audit are retained under round-003. No archive, deletion, publication, ROM or toolkit edits.
