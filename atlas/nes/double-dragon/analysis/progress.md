# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 001 — disassembly active

Baseline established: maps/baseline.json, generated/baseline, analysis/baseline-verification.json; exact rebuild verified, ROM SHA unchanged. Physical size 262160; PRG 16..131088, CHR 131088..262160, MMC1. Baseline is raw export, not classification.

Frontier: file-queue persistent RPC helper analysis/round-001/rpc_server_files.py (live session), rpc.py client. Emulator startup at frame 28 observed Double Dragon title (analysis/round-001/startup.ppm/png), effective banks [12,13,14,15]. Trace aggregates 1197 unique instruction starts, 1290 contextual roots. Startup/menu input sequence currently executing in explore.py; durable request/response queue and runtime.jsonl retain exact calls. No map classifications yet; vector inspection confirms reset $FFE8 physical 131064, NMI $FF16, IRQ $E165. Mapper reset store conservatively ends first static path. NES discovery uses max_instructions, explicit cpu_address/context; generic protocol examples differ.

Next: inspect menu result, classify observed instructions with views and justified static continuations; CHR graphics/header structure; progress missions via RAM $003D hypothesis from external cheat references after clean snapshot. No ready leads existed. No toolkit issues found so far. Phase remains active/incomplete.

### Recovery and first saved classification

Dead file-queue session replaced by direct.py self-contained RPC subprocess drivers. Resume via map.load analysis/state.json, emulator.start and snapshot.import exact local snapshot; inputs must use NES `buttons` array. Generic button/pressed example silently released buttons (NES-001 in toolkit-issues.md).

Saved classification currently 132479/262160 bytes: header, entire CHR image section, final vectors, 1385 fetched code bytes. Each accepted instruction independently decoded with effective view and exact fetched-root artifact. This is structural evidence, not broad gameplay completion. Start-held and long-start-action still show title visually; files named mission1/game-valid also represent title and are historical misleading names, NOT mission visits. Controller reads verify Start bit arrives ($4016 fourth serial bit=1; input-reads.json). Title delay $FE1F/$FE2D has long nested busy loops; testing RAM $000F=0 delay bypass from clean long-start-action snapshot, exact edits/frames in phase_f.py/direct.jsonl. Phase_f active, classifies after batch. Later mission/ending shortcuts still pending.

Current safe saved map analysis/state.json/maps/current.json; latest clean title snapshot long-start-action.snapshot. No new checkpoint yet beyond verified baseline. Phase active, incomplete; not easy-gain exhaustion.

### Verified menu and initialized Mission 1

round-001-interim checkpoint verified byte identical. Current map advanced to 140894 classified bytes after source-backed $E21A initialized menu, real buttons-array Start, and actual Mission 1 street gameplay (main-init-start.ppm/png; city-combat batch ongoing). Early title remains artificial shortcut source, not natural gameplay proof. Cold/warm boot signature obstacle now localized: reset-contracts.txt shows $0103=$AC cold branch parks title; warm branch changes to $53 and routes $E21A. Emulator reset recreates core, so it does not provide warm reset. No further blind title forcing planned.

Latest live driver progression.py imports main-init-start.snapshot per branch; exercises combat and stage/section combinations (1,0),(2,0),(3,0),(3,3), patch $003D/$003E/$003F, $0033=0, health/hearts/lives, PC $E45F at boundary with stack FF. Views and actual screen results must still be inspected before marking visits. Static inference/uniform run evidence saved; phase still active, incomplete.

### Broad progression verified

Corrected save-area patches yielded visually verified mission2 industrial, mission3 forest, mission4 hideout corridor, and rescue room (Marian visible). Exact evidence initialized-stage-{1,2,3}-section-{0,3}-action.ppm/png and same-name snapshots. First uncorrected stage captures show city and are rejected shortcut results. Corrected batches added 1792 code bytes; first city combat/initialization batch added 5492. Final boss candidate and rescue navigation active in final_mechanics.py; natural route remains unresolved but artificial execution grounded in stage initializer contract.

## Round 001 — disassembly pass complete; ROM incomplete

ROM classification: 59.02% (154714 / 262160 bytes classified; 107446 bytes unknown).

Formula: X = 100 × C / T; C counts unique evidence-backed structural bytes in saved internal map, T=262160 includes header/PRG/CHR, U=T−C. Unknown gaps/raw export fallback excluded. Counts: Code 19869, Data 3773, Image 131072. All 154714 classified bytes have evidence metadata; this is not semantic/commentary completion.

| PRG 8 KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 227 | 7965 |
| 1 | 371 | 141 | 7680 |
| 2 | 0 | 275 | 7917 |
| 3 | 69 | 600 | 7523 |
| 4 | 0 | 32 | 8160 |
| 5 | 1067 | 1224 | 5901 |
| 6 | 0 | 0 | 8192 |
| 7 | 0 | 759 | 7433 |
| 8 | 0 | 36 | 8156 |
| 9 | 753 | 0 | 7439 |
| 10 | 1704 | 0 | 6488 |
| 11 | 1228 | 205 | 6759 |
| 12 | 3557 | 126 | 4509 |
| 13 | 2580 | 73 | 5539 |
| 14 | 3412 | 33 | 4747 |
| 15 | 5128 | 26 | 3038 |

Header: 16 Data bytes. CHR banks 0..15: each 8192 Image, 0 unknown (131072 total). Exact unknown complement: round-001/unknown.json.

Execution metric separately: 7862 unique physical ROM opcode starts / 15984 decoded fetched instruction bytes (6.10% of whole image); 2 non-ROM starts, 9703 contextual roots. Union includes artificial scenarios and does not prove natural whole-game reachability.

Final checkpoint: maps/round-001-disassembly-final.json, generated/round-001-disassembly-final, analysis/round-001-disassembly-final-verification.json. Internal map validated and current export generated/rebuilt byte identical; ROM SHA unchanged e00583f6db4cf3709416e93c5c9e5cafe92fbde9a3a1da34cd30770c5d20a2d9. Map SHA f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. Prior baseline/interim/checkpoints preserved. No live server is required: drivers terminate their own RPC processes. Resume map.load state.json, emulator.start, snapshot.import selected durable file, reassert buttons array.

Pass scope/outcomes: baseline from empty store; validated vectors; exact fetched boundaries/context; bounded static calls/branches; uniform generic Data with boundary checks; header/CHR/vector roles; seven consumer-bounded tables. Broad artificial progression verified city combat, industrial, forest, hideout, final arena/rescue room, plus Mode B selection/VS/duel. Final boss and terminal ending remain unverified; scenarios.json records failed and successful shortcuts and bounded attempts. Cold title/incorrect input recipes retained and superseded, not silently treated as gameplay.

Lead accounting: no initial leads consumed. Verified R1-BOOT artificial menu contract, R1-STATIC executable closures, R1-UNIFORM generic runs, R1-CHR image storage; rejected stage-only shortcut superseded by saved-player patch. Mode B ready alternative followed (+983 observed, +307 static bytes), continuation from newly supported calls added 0. Main static closure finished with no new candidates/gain; does not exhaust unknown ROM. Produced R1-STAGE-DATA, R1-FINAL-TRIGGER, R1-WARM-BOOT in leads.json for redirect.

Stopping boundary: easy executable roots/branches/calls and representative gameplay alternatives taken. Residual banked data formats, indirect dispatch contexts and final-event prerequisites require connected redirect research. This is a completed single disassembly pass, not terminal investigation exhaustion. Full current-source commentary has not run; many routine/RAM names remain automatic/numeric.

Toolkit findings: 1 confirmed documentation/API-validation bug (NES-001 input schema silently ignored), 1 missing feature (NES-002 RAM-preserving soft reset), no blockers. See toolkit-issues.md. No toolkit changes, ROM edits, deletion, publication or archive performed.

Compact handoff: handoffs/round-001-disassembly.md. Durable evidence and scripts: round-001/. Reconciliation recovered 1559 accepted annotations from overlapping saved batches, no partial conflicts; explicit artificial comments added. A rolling Mode B summary accidentally reused by its continuation was reconstructed from durable RPC successes; both summaries retained.

## Round 001 — commentary active

Prepared commentary/ from exact disassembly-final map f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. Preparation rebuilt byte identical. Full current-source readability remains pending: Code 19869, Data 3773, Image 131072, explicit unknown 107446. Reviewing instruction-sized export as coherent physical code blocks; no classification/map changes. Final editorial audit reserved.

Commentary milestone: consolidated 9780 instruction-sized wrappers into 248 contiguous physical/CPU source slices and verified exact rebuild. Added substantive source names/explanations for all 2260 classified Code bytes in banks 1/3/5/9, shared RAM symbols, and explicit partial-handler uncertainty. Detailed resume frontier commentary/progress.md; bank 10..15 Code, Data/Image and unknown-gap readability pending. Commentary active; not ready for redirect. No maps/ROM/toolkit changes.

Commentary current frontier: banks 1/3/5/9/10/11/12/13 Code now source-reviewed (11329/19869 bytes), all Data/Image and unknown-gap notes added. Bank13 identifies dual-use question R1-COM-ACAC in commentary/uncertainties.md; coordinator informed, no structural changes. Remaining bank14/15 Code (8540 bytes), symbol/target consistency and review/verification/reading assessment. Latest coherent edit verify byte identical. Commentary remains active.

## Round 001 — commentary phase complete; ROM incomplete

Current-source readability complete across all Code 19869 / Data 3773 / Image 131072, with honest notes on all 107446 Unknown bytes. 9780 instructions reorganized into 248 contiguous physical/CPU execution slices; 564 functional names and shared RAM/object/hardware/audio/table-view symbols; 56 meaningful subsystem review units preserve the 10103-row scaffold. All current readability gaps addressed; unresolved semantics documented in source. Scope assessment commentary/scope-assessment.json and detailed commentary/progress.md. Final editorial audit remains pending as a separate acceptance gate, deliberately not run.

Fresh source verification byte identical: round-001-commentary-final-verification.json. reading-after.asm refreshed; SHA 314fefcab74ef7c71b9e12ad2399c372a10599c81c9cce35772939a5305f23bb. game.asm SHA 11ab7a1410300abc72b51d9735372f1b72efe5f66995ddbb7d24534c4341bd54. Input ROM unchanged; maps/current.json, analysis/state.json and disassembly-final map remain f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. No classification/execution gains claimed in commentary; classification still 154714/262160 (59.02%), unknown 107446.

Source-derived redirect groundwork: variable encounter header/spawn fields, nine-byte location trigger records, twelve-byte profile/nine-byte rectangle consumers, PPU packet schema and MMC1 bank helpers explained. Concrete Static overlaps: bank 13 CPU $ACAC/file $01ACBC..$01ACBE and bank 12 CPU $9B14/file $019B24..$019B27. Earlier fetched/Observed wording corrected by exact saved-map provenance; neither has fetch proof. Decisive closure records retained in commentary/round-001/static-overlap-evidence.json. Follow existing R1-STAGE-DATA/R1-FINAL-TRIGGER plus these bounded selector/path questions in redirect; no terminal exhaustion conclusion.

No new toolkit findings; persistent report: one confirmed defect NES-001, one missing feature NES-002, no blockers (toolkit-issues.md). No toolkit/ROM/map edits, deletion, publish or archive. Local evidence preserved. Compact handoff: handoffs/round-001-commentary.md.

### Same commentary phase — control-flow naming correction completed

Coordinator's provisional acceptance found understood internal branches still numeric. Reopened the same phase, preserved prior source/review/reading, then triaged all 673 unique classified direct control-flow target blocks. Added descriptive mechanical names and updated 884 branch/jump operands using exact saved bank views; no numeric direct branch/jump operands remain. Examples and full triage in handoffs/round-001-commentary.md / commentary/round-001/control-flow-triage.json. 1237 functional source entries, same 56 subsystem units and original 10103-region scaffold; source locations/scope refreshed. No current readability ranges pending after correction. Final editorial audit remains separate/pending.

Fresh exact rebuild and reading refresh pass: round-001-commentary-control-flow-verification.json. game.asm SHA c1090c59e334a36afa24b8bde58d39fe905048fbdc2c94b060d0c2eff3776b3d; reading SHA 158255b53f900561918a0c3097e95c01ef577d8116355a65a04b72e121af8d1b. Prior verified report preserved. Input/maps/internal state unchanged; classification 59.02% with 107446 Unknown bytes. No new toolkit findings/blockers or toolkit/ROM/map edits. Await coordinator acceptance before sequential redirect.

## Round 001 redirect — active

Attempt redirect/r001-a begins from accepted commentary handoff and map SHA f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. Classification unchanged 154714/262160; Unknown107446. Frontier: derive finite encounter domains and component consumption; inspect event and background consumers; independently resolve static overlap contracts and source-prefix continuations. Research only; final editorial gate pending. Disk 28 GiB available.

Redirect milestone r001-a: finite normal encounter/spawn/event records propose2830 Unknown bytes; independent bank11 profile/rectangle tables935, extra background/ModeB/cinematic-table/overlap claims807 (counts overlap; combined union pending). Grounded safe-RAM/callee graph616 Unknown Code bytes; final-room cinematic graph368. These are unaccepted proposals only. Source-backed boss-entry threshold advanced spawn/event13 and visibly revealed boss. Final-room position/timer shortcut exercised full ending cinematic state3..7 and fetched terminal writes; ending-script-completed.png shows reunited couple. Exact methods/results/frontier in redirect/r001-a/result.md. Map/source/ROM untouched; final editorial acceptance pending.

## Round 001 redirect — complete ready batch

Combined independently reviewable proposal:8162 currently Unknown bytes (2357 Code/5805 Data),144 intervals; accepted gain0. Separate existing Static Code2->Data correction at file01ACBC..01ACBE, plus third row byte in proposal. Classification remains154714/26216059.02%, Unknown107446. Exact current complement292 bank-split intervals in redirect/r001-a/unknown-ledger.json. All57 concrete accepted indexed-RAM fallthrough opportunities investigated, local call barriers followed; final cinematic two-direction dispatch resolved separately. Connected and independent encounter/spawn/events, terrain/overlay, geometry, ModeB parameters and cinematic paths accumulated into one batch. Generic patterned geometry/background data is proposed without demanding missing semantics/consumers universally.

Ending cinematic visited with source-backed position and initialized-timer acceleration; actual terminal writes fetched and reunited-couple capture retained. Final opponent entry/event13 visited with representative action inputs; normal boss defeat unverified. This is artificial coverage, not natural victory. Scenarios/gameplay updated.

Ready leads: R1-STAGE-DATA, R1-GEOMETRY-DATA, R1-GROUNDED-FLOW, R1-SAFE-WRITE-FRONTIER, R1-FINAL-CINEMATIC, R1-EXTRA-DATA. R1-FINAL-TRIGGER verified for artificial milestone/contracts; R1-WARM-BOOT deferred with diminished structural prospect and unavailable RAM-preserving-reset prerequisite. Per-lead histories/recipes retained. Complete handoff handoffs/round-001-redirect.md states specific continuation outcomes and deferral reasons; no terminal exhaustion or full classification/readability acceptance claimed. Next action is independent disassembly review of this batch, then full current-source commentary/redirect.

Immutable verification confirms ROM, current/state/frozen maps and accepted commentary source/readable export hashes unchanged. Prior byte-identical verification remains applicable; no source generation/rebuild or map mutation in redirect. No new toolkit issues; existing report preserved. Disk28GiB available; attempt27MiB; no deletion/cleanup/archive/publish. Detailed evidence/results in redirect/r001-a/result.md and immutable-verification.json. Final editorial gate remains pending.

## Round 002 — disassembly active

Input checkpoint round-001-commentary-control-flow; map SHA f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. Reviewing six ready redirect leads against primary ROM bytes, decoded effective contexts, consumer bounds and callee/write contracts. Existing baseline and commentary preserved. Classification remains 154714/262160; Unknown107446 until accepted annotation. No unchanged gameplay replay: representative broad milestones and artificial terminal cinematic evidence retained.

## Round 002 — disassembly complete; ROM incomplete

ROM classification: 62.38% (163530 / 262160 bytes classified; 98630 bytes unknown).

Accepted new unique classified bytes8816. Final kinds: Code23162, Data9296, Image131072. Six ready leads verified against primary bytes, independent configured-release instruction decode/effective context, supported writes/callees, consumer fields and explicit code/data barriers. Initial proposal8162 was mechanically valid but its generic geometry premise was locally false: supported AAA0 continuations call B3EC and BA72 inside proposed Data. Retracted generic draft metadata/RPC preserved; balanced RAM-only routines B3EC..B48E (162) and BA72..BAF4 (130) classified Code,941 remaining generic geometry bytes restored. Independent specific geometry fields remain valid. Existing Static ACAC Code2 retyped Data2 and third row byte Data after selector0..2→01/04/02 always-BNE proof. No Observed promotion from static/source evidence.

Beyond proposal:938 Static Code bytes (includes292 retyped geometry bytes) through21 grounded returning-call/new-callee roots, plus8 bounded spawn data bytes D34C..D354. B3EC/BA72 full stack/return endpoints, F44B player-save pointers/finite loops, F483 descriptors, FBF8 bank restore, FC95 PPU-only and helper RAM writes independently inspected. Continuation graph budget not exhausted; unresolved caller suffixes remain unknown at explicit callee-return/bank and indirect-write contracts. AC20 BRK after known always-BNE is a localized barrier, not code evidence. Evidence: round-002/review-checks.json, continuation-proposal.json, geometry-code-*.json, save-progress-decode.json, continuation-acceptance.json. Initial redirect proposals and draft/retracted records preserved.

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 227 | 227 | 7965 |
| 1 | 371 | 141 | 512 | 7680 |
| 2 | 0 | 275 | 275 | 7917 |
| 3 | 69 | 600 | 669 | 7523 |
| 4 | 0 | 32 | 32 | 8160 |
| 5 | 1435 | 1262 | 2697 | 5495 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 0 | 759 | 759 | 7433 |
| 8 | 0 | 36 | 36 | 8156 |
| 9 | 860 | 0 | 860 | 7332 |
| 10 | 1736 | 0 | 1736 | 6456 |
| 11 | 2508 | 2081 | 4589 | 3603 |
| 12 | 3772 | 2063 | 5835 | 2357 |
| 13 | 2703 | 1135 | 3838 | 4354 |
| 14 | 4350 | 643 | 4993 | 3199 |
| 15 | 5358 | 26 | 5384 | 2808 |

Header16 Data; CHR16 banks each8192 Image/0 Unknown. Accounting sums unique physical bytes; all163530 classified bytes have evidence. Exact residual complement round-002/unknown.json; raw source fallback does not count. No new runtime execution this pass; previous round001 union7862 ROM starts/15984 fetched instruction bytes retained separately (6.10% image). Redirect ending fetches remain separate artificial evidence, not newly replayed or natural victory. Broad missions, ModeB, boss entry and terminal cinematic already visited with durable recipes; no unchanged gameplay repeated.

State saved, maps/current.json exported, internal/stock map validation passes. Fresh checkpoint maps/round-002-disassembly-final.json / generated/round-002-disassembly-final; byte-identical verification analysis/round-002-disassembly-final-verification.json. Map SHA8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4. Input ROM unchanged. Existing commentary/ remains preserved and is now stale for changed/new classification; full current-source commentary carryover required next, final editorial audit pending.

Stopping boundary is nonterminal easy-gain exhaustion for the supported partial graph. Remaining concrete callee/return/bank contracts (geometry BB8B/BD0E/AA2B, actor8AA6/919B, transition C6E4 and bank-switch suffix) need connected redirect research; R2-CALLEE-RETURN/R2-DATA-BOUNDARIES preserve recipes. Not every residual range or game route exhausted. No whole-ROM completion or fidelity compatibility claim.

No new toolkit issues. Existing NES-001 confirmed input documentation/schema bug and NES-002 missing RAM-preserving soft reset remain nonblocking; analysis/toolkit-issues.md preserved. No ROM/toolkit edits, source overwrite, cleanup, archive or publish. Compact handoff handoffs/round-002-disassembly.md.

## Round 002 — commentary active

Entire accepted Round 001 commentary preserved at round-002/commentary-prior-accepted/ before fresh preparation. New baseline map 8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4 prepared byte identical, full 12250-row scaffold retained. Physical instruction carryover underway; unchanged names/comments/operands reused only where CPU alias, instruction bytes/length and physical identity match. New classified code/data, ACAC correction and dependencies remain pending; no partial completion claim. Active records round-002/commentary-work/; no structural edits or final audit.

## Round 002 — current-source readability complete

Complete scope: Code 23162 bytes (11474 instructions / 188 contiguous execution slices), Data 9296, CHR Image 131072; Unknown 98630 bytes retain honest boundary notes. 9779 unchanged instructions carried by physical identity, CPU alias and exact length/text; 1695 new instructions reviewed. All 1247 prior source labels preserved except the retracted ORA name; current1519 labels include meaningful data labels. No numeric direct branch/jump operands remain and all code slice starts are named. Full12250-row scaffold retained, 9994 unchanged rows carried, 65 meaningful review units (56 prior subsystem identities plus save routine/eight data families); current physical ranges/context/source links refreshed. No pending current-source readability range. Final editorial audit remains pending and was not run.

New source explains finite cinematic pose/dwell states, linked-pose effects, audio tails, support planes/rectangles/metadata/thresholds, bounded enemy responses, action hold contacts, terrain/attribute queue producers and collision waits, visible overlay frame selection, spawn activation grid and player progression save/transition. Updated dependencies where former raw tails are now classified. B3EC..B48E and BA72..BAF4 are executable; narrowed geometry Data intervals exclude them. ACAC is nonzero action data. 9B14 biased parameter base is resolved by kind7..12 indexing9B1B..9B20, so prior self-read concern is superseded. D350 consumer uses $AA activation delay; inherited map actor-kind label is a redirect wording correction only.

Fresh byte-identical handoff verification: analysis/round-002-commentary-handoff-verification.json; reading refreshed. Source hashes {"game.asm": "76c95754920f187127c869d32bd61cb451580f6b790f84024463b3223ddcf109", "symbols.asm": "82322fc77c44ea65278b82776197747d75f0b31d4e76eb0355829f56bd6d2efc", "table-views.asm": "99f2dfaa6702a73cf196b93bbef52beb44f209d7cb594365d8156da603234a69"}. Reading SHA be1f83ad3b96548a44fdae1c03c15835c345eb5758edff118a81a3fc5d866a43. Map/state/current/frozen identity 8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4; ROM unchanged. Earlier coherent verification preserved in analysis/round-002-commentary-final-verification.json. Detailed scope commentary/scope-assessment.json and checks analysis/round-002/commentary-work/handoff-checks.json.

Uncertainties/source links in commentary/uncertainties.md: raw helper B86C/file00B87C context[4,5,14,15], raw helper BA15/file01BA25 context[12,13,14,15], inherited D350 activation-delay label, and existing R2 callee/return/data-boundary frontier. Scene identities/geometric units/full indirect extents remain uncertain; no natural victory or runtime gain claim. Full prior commentary preserved at analysis/round-002/commentary-prior-accepted/; fresh preparation baseline immutable.

Toolkit: no new findings; persistent NES-001 confirmed defect and NES-002 missing soft reset remain nonblocking (analysis/toolkit-issues.md). No ROM/toolkit/map edits, deletion/cleanup, publish or archive. Disk 28GiB free, active phase records1.8MiB/commentary50MiB; no cleanup. Ready for sequential redirect after coordinator review; ROM classification remains163530/262160 (62.38%), incomplete.

Final handoff refresh: rewrote new data comments as short format/consumer prose and removed duplicate generated headings; valid prior prose unchanged. Resolved prior 9B14 question using accepted kind7..12 bound (no self-read). Exact prepared scaffold identity/partition checked through the toolkit scaffold reader without running editorial audit. Latest fresh byte-identical report analysis/round-002-commentary-readable-data-verification.json supersedes earlier coherent reports, all preserved. Reading SHA 82f5c3b7895eac2d59b9462bb0258ee157402fc0c0a3b85abfae7a4256442710. Current source hashes {"game.asm": "fcf1daf81df1fa91021aa3650e736a3023997e2f073bf3058cfd94c20b628baa", "symbols.asm": "82322fc77c44ea65278b82776197747d75f0b31d4e76eb0355829f56bd6d2efc", "table-views.asm": "99f2dfaa6702a73cf196b93bbef52beb44f209d7cb594365d8156da603234a69"}. Current review links, uncertainty links and compact handoff refreshed; no pending readability scope.

## Round 002 — redirect active

Input accepted current-source readability report round-002-commentary-readable-data-verification.json; map/state/current/frozen SHA8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4. Source fcf1daf81df1fa91021aa3650e736a3023997e2f073bf3058cfd94c20b628baa; reading82f5c3b7895eac2d59b9462bb0258ee157402fc0c0a3b85abfae7a4256442710. Classification unchanged163530/262160; Unknown98630. Research unique redirect/r002-a; active frontier R2 callee/descriptor contracts plus B86C/BA15 helper and D350 annotation-role reconciliation. Preserve prior geometry counterexample and ACAC/9B14 resolutions; no map/source edits. Disk28GiB available, new attempt4KiB, no cleanup.

## Round 002 — redirect complete ready batch; ROM incomplete

Unique research redirect/r002-a closes all47 exposed current-source JSR-return contexts and6 direct callee roots (53 total) through2808 proposed Unknown Code bytes/1365 instructions, with no remaining graph barriers/budget stops. Independent exact presentation cursor/terminator, palette whole-container partition, text counted records, geometry pose and bank9 contact data methods produce coherent Data claims. Narrow upper-alias MMC1 reset footer method adds21 Static Code/42 Data; one artificial bank1 test confirms mechanics, not natural selection. All source/map/ROM frozen hashes pass redirect/r002-a/immutable-verification.json.

Final proposal16420 unique Unknown bytes =2829 Code/13591 Data,116 bank-split intervals; accepted0. Current classified163530/26216062.38%; Unknown98630 remains unchanged. If all independently pass, Unknown82210. Exact current268-range complement/neighbor/context/dispositions and proposal intersections in redirect/r002-a/unknown-ledger.json. Metadata-only D350 region12004 actor-kind->activation-delay evidence/label correction proposed without extent/type change.

Primary flow.json/flow.py and routine-audit*.json retain return/stack/bank/write contracts; finite24 presentation selections6794newData, palette1119plus19generic remainder, text166, geometry208 plus1224pose, extra5293before overlap union, footer21Code42Data. Data overlaps deduplicated; no code/data collision. Preliminary extra range B0F3..BFE8 hit accepted9-byte JMPtableBFDF..BFE8: preserved extra-preboundary.json and narrowedBFDF. Preliminary presentation override included invalid stage4section1 Code byte: preserved presentation-precontext.json and corrected. Prior B3EC/BA72, ACAC and9B14 corrections preserved; no unchanged experiments replayed.

Footer artificial recipe starts clean emulator, explicit0600 RAM helper/PC/stack/P, disablesNMI, setsMMC1mode2/PRG1 andentersFFE8; actual physical007FF8 fetched[0,1,2,3], nextFFEB maps[2,3,14,15]. Exact recipe/states/contexts/trace summary retained; clean snapshot restored. Initial observer used wrong state key;40 boundedcalls continued into reset, preserved footer-key-failure.json; observer corrected before repeat. No natural-entry/RAM-origin claim or Observed promotion proposed.

Ten ready lead records updated with exact range/context/source/recipe/history. All selected connected graphs and identified concrete47-call frontier investigated; independent data methods continued before packaging. Remaining105 footerNOP bytes need separate layout/entry constraint, original lowerBFE8 bootstrap/warmreset has no improved API/route, variable audio/sprite/terrain residuals retain missing independent entry/container-bound/conflict inspection dispositions; no semantic/live-reader prerequisite. Not a terminal exhaustion decision. Compact handoff handoffs/round-002-redirect.md; detailed findings/frontier/proposal in redirect/r002-a. Final editorial gate pending, current full-source readability accepted unchanged.

Broad progression records preserved; no repeated gameplay or natural victory claim. No new toolkit issues; NES-001/NES-002 unchanged. Disk28GiB available/attempt21MiB, no deletion/cleanup/archive/publish. Next independent disassembly validation then full current-source commentary/redirect.

## Round 003 — disassembly active

Input checkpoint round-002-commentary-readable-data; frozen input state SHA8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4. Ten ready R2 leads independently reviewed against primary source/consumer/stack/bank/extent contracts; all configured instruction views freshly decoded, exact ROM bytes checked, independent presentation/palette/text parsers agree. Primary review round-003/review.md and review-checks.json. First Code/metadata batch saved and validated, then complete Data batch saved/exported/validated. Accepted16420 unique new bytes2829Code/13591Data plus D350 activation-delay metadata correction; final accounting/checkpoint pending. Static provenance retained including narrow footer alias;105NOP bytes remain unknown. Previous commentary unchanged for later carryover. No unchanged gameplay replay, no new runtime or natural-victory claim. Connected frontier follow-up and final verification active; no toolkit/ROM edits.

## Round 003 — disassembly complete; ROM incomplete

ROM classification: 68.64% (179950 / 262160 bytes classified; 82210 bytes unknown).

Accepted16420 unique Unknown bytes =2829 Static Code +13591 Static Data, with metadata-only D350 four-byte activation-delay correction. Final Code25991/Data22887/Image131072; all179950 classified bytes have evidence. Independent per-lead review in round-003/review.md; fresh configured decode1365 flow instructions and7 footer instructions/physical contexts, exact claim-byte identity and independent presentation/text/palette reconstruction in review-checks.json. Generic pose/contact containers accepted with exact neighboring code boundaries after fullhex and consumer inspection; prior geometry and bank9 JMP boundary corrections preserved. No new counterexample/retraction this pass. Unsupported105footerNOP bytes remain unknown. Narrow alias/reset preconditions and artificial-probe provenance remain explicit.

Connected batch exceeds original helper/return lead limits: all53 roots reviewed, including47 prior source-frontier contexts, switched geometry/terrain returns, contact/reaction/score/experience and audio RAM helper dependency. Fresh continuation check round-003/frontier-check.json inspected304 direct edges from new flow: all resolve accepted Code; no remaining classified JSR unknown-return frontier. No new arbitrary static scan, unchanged gameplay replay or new runtime execution. Broad four-mission/ModeB/boss-entry/artificial-terminal routes remain preserved; natural victory unresolved.

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 227 | 227 | 7965 |
| 1 | 374 | 147 | 521 | 7671 |
| 2 | 0 | 275 | 275 | 7917 |
| 3 | 245 | 606 | 851 | 7341 |
| 4 | 0 | 2178 | 2178 | 6014 |
| 5 | 1472 | 5920 | 7392 | 800 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 3 | 765 | 768 | 7424 |
| 8 | 0 | 36 | 36 | 8156 |
| 9 | 1578 | 3965 | 5543 | 2649 |
| 10 | 1752 | 0 | 1752 | 6440 |
| 11 | 3321 | 3503 | 6824 | 1368 |
| 12 | 3928 | 2065 | 5993 | 2199 |
| 13 | 2804 | 1157 | 3961 | 4231 |
| 14 | 4558 | 655 | 5213 | 2979 |
| 15 | 5956 | 1372 | 7328 | 864 |

Header16 Data; CHR16x8192 Image/zeroUnknown. Exact physical complement round-003/unknown.json; accounting round-003/accounting.json, unique counts include header and allCHR. Execution separate: prior round0017862 ROM starts/15984 fetched instruction bytes, redirect artificial terminal/footer observations retain separate traces and limitations; no Static promotion to Observed.

State saved/exported maps/current.json, internal and stock map validation pass. Fresh maps/round-003-disassembly-final.json and generated/round-003-disassembly-final, byte-identical analysis/round-003-disassembly-final-verification.json. Map SHAcab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d. Input/game.nes unchanged; accepted commentary/source untouched for next full-current-source carryover. Readability now needs changed/new scope review; final editorial audit pending. No full ROM or hardware/game compatibility claim.

Single-pass easy-gain frontier exhausted, nonterminal. Remaining audio/sprite/terrain mixed containers need independently grounded entries, bounds and local conflict review;105footerNOP bytes need padding/entry/layout evidence; lowerBFE8 natural bootstrap/warmreset cannot reuse upperalias proof or cold reset. These are concrete redirect research prerequisites, not requirements for semantic recovery/live readers. New coherent data accepted now. No task interruption claimed as completion and no terminal rejection review claimed.

Ten ready R2 leadIDs consumed/verified with histories retained in leads.json; next full current-source commentary then redirect. No new toolkit issues; persistent NES-001 confirmed documentation/schema bug and NES-002 missing RAM-preserving soft reset remain nonblocking, analysis/toolkit-issues.md preserved. No ROM/toolkit edits, deletion/cleanup, archive or publish. Compact handoff handoffs/round-003-disassembly.md.

## Round 003 — commentary active

Entire accepted ROUND002 commentary preserved by directory move to round-003/commentary-prior-accepted before fresh preparation. Current map SHA cab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d; scope Code25991/Data22887/Image131072/Unknown82210. Active frontier: prepare expanded baseline; carry exact unchanged instruction identities and valid prose/dependencies; review all new code/data and affected references; full-scope checks, fresh verification and reading refresh before successful handoff. Final editorial audit pending. No map/state/ROM/toolkit changes.

## Round 003 — commentary complete; ROM incomplete

ROM classification unchanged:68.64% (179950/262160), Code25991/Data22887/Image131072/Unknown82210. Full current-source readability complete; no deferred ranges. Entire accepted ROUND002 commentary preserved before fresh preparation in round-003/commentary-prior-accepted. All11474 prior instruction identities and1519 prior labels retained;1372 fresh instructions mechanically explained,12846 total in156 compact execution slices. Current1738 labels; all direct control-flow targets/slice starts named. All14403 scaffold rows and153 compact units have refreshed source links, physical ranges and effective context; classification scaffold unchanged. Accepted presentation/palette/text/contact/pose formats and generic boundary fallbacks explained; affected stale unknown-helper/return prose corrected. Narrow coordinator check fixed ExperienceHundreds ($42): packed$41 carries per100, level advance when$42 reaches10, preserving exact bytes.

Fresh byte-identical verification round-003-commentary-final-verification.json and refreshed commentary/reading-after.asm. Frozen/current/state map SHA cab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d; ROM unchanged. Scope commentary/scope-assessment.json, review commentary/review.json, exact checks/hashes round-003/commentary-work/handoff-checks.json. Current-source review is distinct from final editorial acceptance; audit not run and editorial gate pending. Uncertainties/redirect questions commentary/uncertainties.md cover105footerNOP/layout/loweralias, grounded audio/graphics/terrain container entries/bounds, scene/axis/array meanings and natural victory/warmreset limitations. Static vs artificial provenance retained; no unchanged gameplay replay or semantic research demanded for generic Data. No terminal exhaustion claim.

No new toolkit issues; NES-001 confirmed bug/NES-002 missing feature unchanged/nonblocking, toolkit-issues.md preserved. No map/state/ROM/toolkit edits, deletion/cleanup, archive or publishing. Full source/assets/evidence stay local. Compact handoff handoffs/round-003-commentary.md; next sequential redirect after coordinator acceptance.

## Round003 redirect active — r003-a

Input accepted commentary source9339b59c8fd84d56d3a3c6674dc35a5191304662de45ffc472033e926a92c30c; map/state cab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d, Unknown82210. Research only; accepted gain0. Graphics consumer decomposition currently covers15486/15601bytes in C010..FD01 with no knownCode conflicts, but invalid pose-index combinations remain explicitly unresolved. Audio22-entry dispatch table yields87newCode bytes and request43/header/stream/instrument parsing accounts7094bytes before envelope/pitch extension; exact primary artifacts analysis/redirect/r003-a. Terrain preliminary full-domain method exposes overlapping row lists and requires correction of row/selector interpretation; no claim accepted or speculative blanket proposal. Frontier: complete independent consumer/extent/format/conflict checks for audio and graphics (including connected bank4 graphics), correct terrain dimensional reasoning, then assess remaining identified promising avenues. No unchanged gameplay replay, ROM/toolkit/map/source edits or terminal handoff.

ROUND003 redirect r003-a active update: coherent indirect graph now includes enemy/player/prop, sixcinematic tables and23word/86record actor-action directory,25handler tables,6137newCode before additional independent statichelpers. Localized prop-table eight-versus-ten-word counterexample preserved. Initializer58byte correction documented in findings: EC18/BRK limits return/natural interpretation, not independently supportedCode role. FixedFFEB threeNOP/JMPFF3D path now grounds reset-prologue inspection while105other-bankNOPs remain distinct. Working research union6902uniqueUnknownCode+71264uniqueUnknownData=78166, residual4044ifaccepted; accepted0, map unchanged. Frontier finalmathhelpers/associatedparameter and patternedgenericData/boundary review, then exactunknownledger/combinedlead packaging and concrete remaining-avenue assessment. All artifacts analysis/redirect/r003-a; no terminal claim.

## ROUND003 redirect complete-ready batch — nonterminal

Six ready leads in analysis/leads.json; compact handoff handoffs/round-003-redirect.md, all primary artifacts redirect/r003-a. Proposed82103uniqueUnknown (7068Code/75035Data), accepted0; current82210Unknown unchanged,107residualifallaccepted. Current228range exact complement/dispositions in unknown-ledger.json; 3336Codeviews identitychecked, noCode/Data orData/existingCode conflicts. Containers split aroundnewcode,25indirecttables/allnonzerohandlersfrom86actionrecords and concrete independentstaticservices followed. InitializerEC18/BRK rejection corrected to scope behavioral return rather thanCode role. Pitchlow65/high64difference fixed. Remaining105NOPs+2isolatedRTS have actual competing-role/evidence reasons in remaining-avenues.md; this is a ready batch, not terminal exhaustion. ROM/map/state/source/reading hashes unchanged; configuredbinary only, no new runtimeexecution or toolkitissues, no archive/publishing/deletion. Next independent disassembly must validate exactUnknown claims and preserve existing strongerannotations, then full commentary/redirect. Finaleditorialacceptancepending.

## ROUND004 disassembly active

Frozen input map/state cab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d; 179950 classified/82210 Unknown. Independent review frontier: six R3 ready families, primary consumer formats, all proposed code contexts and callee/mapper/stack contracts, broad generic-container boundaries and local alternatives. Proposal is not acceptance; 107 residual bytes retained pending separate evidence. Prior commentary preserved unchanged. No runtime replay or toolkit/ROM changes. Disk28GiB free; no scratch cleanup/deletion.

ROUND004 independent review complete before edits: review.md assesses each primary family, competing code/data roles, exact boundaries and localized exceptions; fresh configured decode3336 views/7068Code bytes,887 graphics groups,42unique headers from43requests,25dispatch tables/86action records;672direct edges have no Unknown target in effective context. EC18 return-contract barrier explicitly retained; post-call structure classified without return assertion. Supported batch82103uniqueUnknown; no classification/reachability conflation. Next apply only Unknown slices, preserving all prior regions and accepted commentary.

ROUND004 complete annotation milestone:7068StaticCode/75035StaticData applied only to Unknown,3323instruction regions and220Data slices. State saved/exported and internal validation passed. Fresh round-004-disassembly-final checkpoint verification active; prior source retained, no new runtime.

## ROUND004 disassembly complete; ROM incomplete

ROM classification: 99.96% (262053 / 262160 bytes classified; 107 bytes unknown).

Accepted82103 unique Unknown bytes:7068 Static Code/75035 Static Data. Final Code33059/Data97922/Image131072; every classified byte has evidence. Independent review round-004/review.md, fresh configured decode3336views,887graphics groups,43requests/42unique audioheaders,25dispatch tables/86actionrecords,672direct edges with no remaining Unknown target. Boundary/primary-byte checks round-004/data-boundary-checks.json; all14181 prior regions and accepted commentary retained unchanged. No new Observed execution or natural-entry promotion.

Graphics/terrain/audio generic containers accepted after actual role/consumer, full literal-gap and neighboring boundary review; invalid pose selection/terrain7DCC exclude universal schemas, not generic non-code. Terrain191Code bytes split out. Effects0003 are RAM instrument references; pitchlow65/high64. PropD8F4/D920/D94C eight-word endpoints retained. BBBEinitializer58bytes structurally accepted with EC18midinstruction/BRK and unresolved ordinary return explicitly preserved. Connected handlers, arithmetic/controller/PPU/reset services and associated parameters reviewed together, beyond original lead bounds.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 565 | 7612 | 8177 | 15 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 245 | 7932 | 8177 | 15 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1959 | 6218 | 8177 | 15 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 3 | 8174 | 8177 | 15 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1578 | 6599 | 8177 | 15 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3367 | 4810 | 8177 | 15 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5238 | 2939 | 8177 | 15 |
| 14 | 6910 | 1280 | 8190 | 2 |
| 15 | 6503 | 1689 | 8192 | 0 |

Header16Data; CHR131072Image/zeroUnknown. Counts round-004/accounting.json and exact residual round-004/unknown.json. Seven15byteEA tails at003FFB/007FFB/00BFFB/00FFFB/013FFB/017FFB/01BFFB retain padding/lower-alias-slide ambiguity; isolatedRTS01C91F/01D0DB lack supported entry/role. No forced100%; no terminal exhaustion claim. Remaining recipes require discriminating boundary/entry/layout evidence or localized independent inference; unchanged artificial replay cannot distinguish roles.

State saved/exported and validated; fresh maps/round-004-disassembly-final.json, generated/round-004-disassembly-final and analysis/round-004-disassembly-final-verification.json verify byte-identical rebuilding. Map SHA359774feb6e19228233c9632dfa7631df0de0eeb6cfded2d0091a81ede5f27ec. ROM and prior commentary/source unchanged. Full current-source commentary now required; final editorial audit pending. No hardware/game compatibility or natural victory/warm-reset claim.

Broad four-mission/ModeB/boss/artificial-terminal scenarios already visited; no unchanged replay and no new runtime. Single disassembly easy-gain pass complete, nonterminal; sixR3leads verified with histories preserved. Next sequential commentary then redirect. No new toolkit issues; persistent NES-001 bug/NES-002 missing soft reset remain nonblocking, analysis/toolkit-issues.md preserved. No toolkit/ROM edits, deletion/cleanup, archive, publication or internal-state sharing.

## ROUND004 commentary active
Entire ROUND003 accepted commentary preserved in round-004/commentary-prior-accepted before fresh preparation. Fresh baseline byte-identical; exact instruction carry underway. Active frontier: all newly classified code/data and affected dependencies, followed by full source scope assessment and fresh verify/read. Final editorial audit pending.

ROUND004 commentary coherent batch: carried12846/new3323 instructions,16169 total/161 slices. Functional root/branch names, finite dispatch and action-prefix formats, terrain/graphics/audio generic fallback notes and stale dependency claims updated. Coherent byte-identical rebuild passed (source8640b4526d5ea309be4d4a4855e8db021423e517536aeeaded6b5f218922c7f9). ExperienceHundreds correction preserved. Active frontier: exact full-scope review/source links, mechanical consistency checks and final verify/read. Current residual/EC18 questions published in commentary/uncertainties.md; no terminal decision or final audit.

## ROUND004 commentary complete; ROM incomplete

Full current-source readability complete; no deferred ranges. Entire prior accepted commentary preserved before preparation. All12846 instruction identities/1738labels retained,3323 fresh instructions;16169total/161slices/2190named entries. Full17733-row scaffold and293compact units reviewed with refreshed physical ranges/effectivecontexts/source links. Functional new subsystem/branch/RAM names and formats cover all classifiedsource; affected stale dependency/reset/queue/render prose corrected. ExperienceHundreds correction retained.

Fresh byte-identical round-004-commentary-final-verification.json and refreshed reading-after.asm; exactchecks round-004/commentary-work/handoff-checks.json, scope commentary/scope-assessment.json. Source SHA dda244eb7447abd0efeba13902e9a2a3bc3292e4d90b8f16d2e1f299ca46cfc0; maps/state/frozen SHA359774feb6e19228233c9632dfa7631df0de0eeb6cfded2d0091a81ede5f27ec unchanged. Classification99.96%(262053/262160),107Unknown; Code33059/Data97922/Image131072. No classification or terminal claim.

Remaining107/EC18/selector questions published in commentary/uncertainties.md, primary history retained. Next sequential redirect; final editorial audit pending and not run. No new toolkitissues, runtime replay, ROM/toolkit/map/state edit, deletion/cleanup, archive or publication. Handoff handoffs/round-004-commentary.md.

## ROUND004 redirect r004-a — nonterminal ready105StaticCode

Corrected lower-vector inference from primary footers/current source: mode2[0,1,2n,2n+1] upper vectorBFE8 enters physical003FF8 lowerINC$FFEB; EA reset writes preservePRGselector n while changing to mode3, nextBFEB resolves to bankn15NOPfragment. Prior JMPFFE8 evidence bypassed these bytes, so did not reject this independent encoded-origin/control/bank route. Bounded artificialPRG1 JMP($FFFC) corroborates mapperRMW/15NOPfetches only; natural selection unclaimed. Seven exact contextual decodes, proposal, selected trace and recipe in redirect/r004-a; R4-LOWER-VECTOR-SLIDES ready105Code, accepted0. R2history preserved with correction.

Independent scan all16169current-source instruction starts plus fullPRG pointer occurrences/neighbor/dispatch contracts leaves isolatedRTS01C91F/01D0DB materially ambiguous; no forcedData/Code. Exact currentUnknown107 ledger/dispositions, current-source question triage and candidate-specific review in r004-a/findings.md. If105 accepted residual2; nonterminal handoff handoffs/round-004-redirect.md. No supported ready continuation withheld. Next independentdisassembly/fullcommentary/actualresidualredirect; finaleditorialauditpending.

ROM/state/maps/source/reading hashes unchanged (r004-a/immutable-verification.json); existing byte-identical commentary verification retained. No toolkit edits/newissues; NES-001/NES-002 nonblocking. Disk28GiBfree/attempt480KiB; no deletion/archive/publication/sharing.

## ROUND005 disassembly — pass complete, ROM incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded100.00% does not establish completion: exact2Unknown remain at01C91F/01D0DB. Accepted105StaticCode from R4-LOWER-VECTOR-SLIDES, final Code33164/Data97922/Image131072. Every classified byte has evidence. Independent primary review [round-005/review.md](round-005/review.md); configured fresh decode105NOP instructions plus7prefix views and RPC validation in round-005/rpc.jsonl. Encoded mode2 upper vectors BFE8 enter fixed-low physical003FF8 INC FFEB; reset retains selector while changing to fixed-last mode, so lower successor BFEB selects bankn's15NOP fragment. Preserve natural-selection/downstream-success uncertainty. Stop BFFA before existing hardware-vectorData; no recursive reinterpretation. Appended7lowerprefix views retaining all prior upperviews/evidence and every other prior region unchanged. No new runtime or Observed promotion.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 580 | 7612 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 260 | 7932 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1974 | 6218 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 18 | 8174 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1593 | 6599 | 8192 | 0 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3382 | 4810 | 8192 | 0 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5253 | 2939 | 8192 | 0 |
| 14 | 6910 | 1280 | 8190 | 2 |
| 15 | 6503 | 1689 | 8192 | 0 |

Header16Data, CHR131072Image; exact accounting round-005/accounting.json. Isolated RTS remain materially ambiguous after primary neighbor/dispatch/direct-entry/pointer review in redirect/r004-a/findings.md and isolated-entries.json; negative references are not Data proof, single legal decode not Code proof. No supported connected continuation withheld. Broad fourmission/ModeB/boss/artificialterminal histories reused without unchanged gameplay or speculative RAM replay. Nonterminal singlepass handoff: next full current-source commentary then actual-residual redirect. Final editorial audit pending; no wholeROM/fullcompatibility claim.

State saved/exported/validated; fresh checkpoint maps/round-005-disassembly-final.json and generated/round-005-disassembly-final verified byte-identical by analysis/round-005-disassembly-final-verification.json. Map SHAcf6898f5eacdbf4ff78014d80baab20bd0386855cedb37eb4b42f78499309d47. ROM and all prior source/commentary/accepted verification unchanged. Following commentary must update footer unknown comments/lower entry explanations and stale audio-dispatch sentence game.asm:8105 (accepted22word table extent already bounded); no source edits in this phase.

No new toolkit issues; persistent [toolkit-issues.md](toolkit-issues.md) NES-001/NES-002 remain nonblocking. Disk28GiB free atstart, small evidence/no cleanup; no ROM/toolkit edits, deletion/archive/publication or sharing internal evidence. Classification and execution/readability/editorial completion remain separate.

## ROUND005 commentary active
Entire prior accepted commentary preserved in round-005/commentary-prior-accepted before fresh byte-identical prepare. Active frontier: exact physical/context carry, seven slides and affected reset/vector/audio prose, full scaffold/source links, fresh verify/reading. Classification 100.00% (262158/262160); two Unknown, not ROM complete. Final editorial audit pending.

## ROUND005 commentary active
Entire prior accepted commentary preserved in round-005/commentary-prior-accepted before fresh byte-identical prepare. Active frontier: exact physical/context carry, seven slides and affected reset/vector/audio prose, full scaffold/source links, fresh verify/reading. Classification 100.00% (262158/262160); two Unknown, not ROM complete. Final editorial audit pending.

## ROUND005 commentary — current-source complete, nonterminal
Full current-source readability complete, no deferred ranges. Classification 100.00% (262158/262160); exactly two Unknown at $01C91F/$01D0DB, so ROM remains incomplete. Code33164/Data97922/Image131072.

Entire prior commentary preserved at analysis/round-005/commentary-prior-accepted before fresh byte-identical prepare. Reused all16169 exact prior instruction identities,2190 names and293 units with dependency checks; seven Static lower slides add105 instructions/seven names/seven units. Total16274 instructions,2197 names,300 units; all17733 scaffold rows have current source links and reviewed summaries. Generic Data/layout limits, consistent RAM names and ExperienceHundreds correction retained. No mandatory whole-source reread or cosmetic rewrite.

Explained mode-2 BFE8 fixed-low INC, retained selector n, mode-3 lower BFEB fifteen-NOP continuations and BFFA vector-Data boundary. Retained canonical upper FFE8 source and all old views/evidence; review contexts include new lower preconditions. Natural selection/downstream bootstrap unresolved; artificial bank1 trace corroborates mechanics, not all-bank observations or intended code alone. Corrected stale audio dispatch extent to accepted22 words while retaining selector eligibility limits.

Fresh byte-identical verification: analysis/round-005-commentary-final-verification.json; reading-after.asm refreshed. Exact scope/carry/hash checks: analysis/round-005/commentary-work/handoff-checks.json. Current/frozen/state map SHA cf6898f5eacdbf4ff78014d80baab20bd0386855cedb37eb4b42f78499309d47. Source SHA a2699a43caa0265937065a64e4480c7ebb37714ca9a4fcb97a21ba4fa6fe9f0f.

Two isolated RTS remain honest competing Code/Data roles with mechanical boundary notes. Natural mapper selection/bootstrap, EC18 ordinary return and existing semantic/layout limits remain in uncertainties.md. Next separate redirect assesses actual residual/rejection premises; no terminal decision here. Final editorial audit pending and not run. No map/state/ROM/toolkit edits, runtime replay, cleanup/deletion/archive/publish. No new toolkit issue; NES-001/NES-002 nonblocking.


## ROUND005 redirect — r005-a
Input round-005-commentary-final, map cf6898f5eacdbf4ff78014d80baab20bd0386855cedb37eb4b42f78499309d47; source a2699a43caa0265937065a64e4480c7ebb37714ca9a4fcb97a21ba4fa6fe9f0f. Active input/frontier persisted before substantive review. Current operation: candidate-specific rejection review complete; exact two-byte ledger and independent JMP/RTS comparison saved in analysis/redirect/r005-a/. Current-source opportunities and prior sound primary results reconciled; no new ready proposal. Preparing final immutable checks and terminal-incomplete handoff for coordinator inspection. No audit or classification changes.

ROUND005 redirect complete: TERMINAL INCOMPLETE, no ready leads, proposed0/accepted0, exact2Unknown unchanged. Rejection review and handoff persisted; no interrupted work or useful supported continuation withheld. Map/state/frozen/source/ROM immutable checks pass. Final editorial acceptance remains pending.

## ROUND005 final editorial review active
Targeted review complete using prior accepted scope and post-redirect terminal assessment. No source edit needed. All scaffold rows/units reviewed; official audit running. Exact2Unknown remain, terminal incomplete. Earlier metadata preserved in round-005/editorial-prior/.

## Final editorial acceptance — ROUND005
Targeted review and official audit passed. No source changes were needed; all17733 scaffold rows and17689 embedded unit references (300 distinct units) accepted. Fresh byte-identical verification analysis/round-005-editorial-final-verification.json and refreshed reading-after.asm; official audit analysis/round-005-editorial-audit.json. Source SHA a2699a43caa0265937065a64e4480c7ebb37714ca9a4fcb97a21ba4fa6fe9f0f unchanged, maps/state/frozen and ROM identities unchanged. Full16274 instructions/2197 names reviewed; no editorial/readability gaps. Final checks round-005/editorial-final-checks.json; rationale commentary/editorial-audit.md. Prior metadata preserved round-005/editorial-prior/.

Coordinator accepted terminal incomplete after actual residual/rejection review:262158/262160 classified (100.00% rounded), exactly2Unknown01C91F/01D0DB. Editorial acceptance is not ROM classification completion. Semantic/natural-entry/layout uncertainties remain honestly documented. No source/map/state/ROM/toolkit edits, runtime, cleanup/archive/publish; no new toolkit issue, NES-001/NES-002 nonblocking. Coordinator handles remaining archiveoptions/completion documentation.

## Coordinator terminal handoff — orchestration complete, ROM incomplete

Sequential ROUND005 redirect completed candidate-specific rejection review; coordinator inspected decisive current-source control/stack/bank-consumer evidence and accepted terminal incomplete, not blocked/interrupted. No ready leads or useful changed method remain. Classification **100.00% (262158/262160 bytes classified;2Unknown)**, rounded; exact physical01C91F/01D0DB. Final checkpoint maps/current.json SHA cf6898f5eacdbf4ff78014d80baab20bd0386855cedb37eb4b42f78499309d47.

Final editorial acceptance passed official audit, fresh byte-identical verification and refreshed reading; current source hashes independently checked. See handoffs/round-005-editorial.md and coordinator/final-commentary-check.json. Map/store validation and ROM identity pass. archive-options.json final inventory preserves conclusions/handoffs/history and explicitly omits only inspected disposable duplicates/scratch; no archive executed. Final handoff final-handoff.md; requirements acceptance coordinator/completion-audit.md. All local history retained; no ROM/toolkit changes, publication or cleanup. Reopen only on new evidence, justified changed inference/method or explicit reassessment. ROM classification is not complete.

## ROUND006 disassembly — explicit user-directed residual fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the explicit user fallback authorization: 262158 previously evidence-backed structural bytes plus 2 Manual generic Data bytes. It is not proof that all bytes have evidence-backed roles. Exact current physical complement was verified FIRST as offset117023 ($01C91F) length1 and119003 ($01D0DB) length1, both bank14, before mutation; total2 meets user limit<=10. Evidence: round-006/exact-input-complement.json. Only these residuals were annotated through supported map.annotate, Manual provenance, generic Data, meaning unknown; no new semantic labels or execution claims. Both bytes remain mechanically $60 with prior redundant RTS Code versus literal/padding Data ambiguity unresolved. Explicit user direction, not newly proven non-code, supplies fallback authority. Prior bounded inspection and rejection rationale remain at redirect/r005-a/rejection-review.md and prior-final-handoff.md in round-006.

Code33164/Data97924/Image131072; Header16Data, CHR131072Image. All old regions unchanged; added two regions only. State saved, map exported, supported validation passed; unique fresh checkpoint maps/round-006-disassembly-fallback-final.json, generated/round-006-disassembly-fallback-final, byte-identical verification analysis/round-006-disassembly-fallback-final-verification.json. Current map/state/checkpoint SHA 7d5c563be56ba63060dbf0c0e413ce6f948be63f6943432f005d645a81404863. ROM identity unchanged, prior commentary/source unchanged. Exact accounting and RPC: round-006/accounting.json, round-006/rpc.jsonl.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 580 | 7612 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 260 | 7932 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1974 | 6218 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 18 | 8174 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1593 | 6599 | 8192 | 0 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3382 | 4810 | 8192 | 0 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5253 | 2939 | 8192 | 0 |
| 14 | 6910 | 1282 | 8192 | 0 |
| 15 | 6503 | 1689 | 8192 | 0 |

Consumed explicit residual fallback authorization only; no research leads produced, no new runtime, gameplay or open-ended research. No new toolkit issues; persistent NES-001 confirmed bug/NES-002 missing soft-reset remain nonblocking (toolkit-issues.md). Disk28GiB free at start,27GiB at handoff; small added artifacts, no cleanup/deletion. No ROM/toolkit changes, archive/publication or internal-data sharing. Disassembly phase complete; next separate commentary reconciles changed annotations/coverage metadata and carries sound existing review credit. Final review remains separate and was not run here. Historical terminal-incomplete conclusions are preserved as historical judgments before the explicit fallback, not silently recharacterized as proven Data.

## ROUND006 commentary — complete current source; Manual fallback reconciled

All currently classified source is readable; no deferred ranges. Current coverage is 262160/262160, zero Unknown: 262158 evidence-backed bytes plus two user-directed Manual Data fallback bytes. The fallback at physical117023/$01C91F and119003/$01D0DB is not newly proven Data; redundant RTS versus literal/padding roles and meaning remain unresolved.

Preserved the entire previous accepted commentary under analysis/round-006/commentary-prior-accepted before establishing a separate freshly generated, byte-identical verified baseline. Reconciled the new scaffold by physical offset/length. All17733 physical rows remain; the two old Unknown rows now match current Data/Manual annotations. All16274 instruction lines,2197 names,300 units, symbol definitions and table-view aliases carry unchanged. Source explains the Manual provenance and competing roles beside each byte. Prior mode-2/MMC1 lower-slide contexts, finite audio/terrain/action formats, generic-data limits and ExperienceHundreds correction remain valid. No source readability backlog remains.

Fresh maintained-source verification passed byte-identically: analysis/round-006-commentary-final-verification.json. reading-after.asm refreshed. Source game.asm SHA254f879d0972473001b1c0bc377d6454b52087e3aed9dc763babd19fb241f7fb. Current/frozen/state/source-map SHA7d5c563be56ba63060dbf0c0e413ce6f948be63f6943432f005d645a81404863. ROM SHAe00583f6db4cf3709416e93c5c9e5cafe92fbde9a3a1da34cd30770c5d20a2d9 unchanged. Scope and carry checks: analysis/round-006/commentary-work/handoff-checks.json and commentary/scope-assessment.json.

Structural Code/Data ambiguity, natural mapper/bootstrap selection and success, EC18 ordinary return, original layout/selector eligibility and natural victory/warm-reset limits remain explicit in uncertainties.md. These are unresolved interpretations, not omitted readability. Historical ROUND005 terminal-incomplete conclusions and final editorial results remain retained in prior source/history. Current final editorial acceptance is pending; no audit run in this phase. Next separate acceptance worker performs that gate. No toolkit, map/state/ROM mutation, runtime replay, cleanup/deletion/archive/publish or new research; NES-001/NES-002 remain nonblocking.

## ROUND006 coordinator final acceptance — batch recovery complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Exactly262158 prior evidence-backed bytes plus2 user-directed Manual generic Data bytes; unresolved code/data ambiguity and unknown meaning remain explicit. Separate sequential workers completed fallback, full current-source commentary and final review. Strict supported editorial audit passed with fresh byte-identical verification, current reading copy and independent map/inventory/source identity check. No pending ranges or acceptance gates remain. Final map/checkpoint SHA7d5c563be56ba63060dbf0c0e413ce6f948be63f6943432f005d645a81404863; source SHA254f879d0972473001b1c0bc377d6454b52087e3aed9dc763babd19fb241f7fb.

Final handoff final-handoff.md; requirement audit coordinator/batch-fallback-completion-audit.md; fallback authority coordinator/manual-fallback-record.md; strict audit round-006-editorial-audit.json and round-006-editorial-final-verification.json; independent coordinator/round-006-final-commentary-check.json. Prior terminal and full commentary history retained. archive-options.json refreshed using actual archive.py contract to preserve final fallback/handoffs/conclusions and account for every Markdown file. No archive/deletion/publication/ROM/toolkit changes; internal materials remain local. Other semantic/compatibility limitations and nonblocking NES-001/NES-002 remain. This completes authorized recovery, not proof of every byte's meaning or role.
