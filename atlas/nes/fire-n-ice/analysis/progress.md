# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress
Baseline established: maps/baseline.json and generated/baseline verified byte-identical in analysis/baseline-verification.json. Configured release binary unchanged. Physical image: 262160 bytes, mapper 4, 131072-byte PRG and 131072-byte CHR.
Persistent JSON-RPC subprocess broker: analysis/round1/server.py (tool session 66651). Requests/responses retained under analysis/scratch; latest forward timeline starts request 2. Bounded 30-frame slices, 15-second execution timeout, zero detail capacity; aggregate-drop count zero at frame 30. Initial failed standalone prototypes exited after timeout; their rpc-log is preserved, not used as continuing evidence.
Current frontier: logo/title sequence; frame 30 confirms TECMO logo. Effective PRG contexts observed [8,9,14,15]. Classified map not yet populated. Initial reset/NMI/IRQ vectors physical 0x2000A..0x2000F encode E003/E000/E006. Worker actively progressing and preparing observed-context discovery; no terminal stopping decision.

### Round 1 accepted batch 1
Accepted 985 instruction regions (2131 bytes) from menu2 five-frame trace and conservative static closure. Evidence: analysis/round1/menu2-roots.json, menu2-candidates.json, menu2-accepted.json and menu2-summary.json. map.validate passed; state/current map saved. Root provenance is Observed only for actual fetch starts, closure Static. Snapshot was natural state resumed from frame180 cinema then Start press/release; this remains cinema, not verified title or gameplay.
Broker exit143 required snapshot resume; replaced broker with bounded direct orchestrator scripts. A local pagination mistake caused repeated empty query pages and was corrected; no toolkit defect. Historic logs retained. Current frontier script experiment3.py advances cinema bounded 600 frames with trace disabled then enables trace and presses Start. No classification for untraced instructions.

### Corrected input premise / current frontier
Supersedes prior press descriptions: NES emulator.input requires `buttons` array, not shared protocol button/pressed fields. Old requests silently applied empty sets; they were natural no-input cinema advances. Root execution remains valid but Start-skip was not tested. Added confirmed documentation/API mismatch NES-001 to toolkit-issues.md. experiment4.py now uses explicit arrays and releases. Latest saved map after title3: 1243 instruction regions, 2704 classified PRG bytes. All old broker claims above are historical; broker exited143. Current direct scripts terminate after saving snapshots/maps, no live broker requirement.

### Accepted structure and real title
Correct buttons-array Start sequence (experiment4) reached Fire 'N Ice US-style title/license screen, analysis/round1/menu4.png. Accepted further 722 instructions/1531 bytes (menu4); prior title3 adds 258/573. world5 transition trace adds zero bytes; screen was still fading, not a claimed world visit.
Static structure batch: iNES 16-byte header, 131072-byte CHR pattern storage, six interrupt-vector bytes and maximal long constant PRG runs accepted via map.annotate. Exact generic run ranges and neighboring bytes in analysis/round1/data-review.json; no unsupported fill purpose or consumer claim. Header/CHR boundaries fixed by validated cartridge geometry. All data annotations Static. Current state and map validated/saved. Current frontier: experiment6 resumes transition for 90 bounded frames to inspect game options; later world/round visits pending.

### Static entry contracts
Accepted 1310 additional static instructions /2639 bytes, from observed bank-window entry contracts plus leading homogeneous JMP tables. Independent support detailed in analysis/round1/jump-contract-review.md, including actual fetched leading vectors in banks0/1/6 and bank8 initialization. No bare pointer-target classification; conservative discovery barriers preserve calls/mapper ambiguity. Saved jump-contracts.json, jump-candidates.json, jump-accepted.json. Map validated/saved. Current frontier experiment9: correct Start ten frames from stable story, sixty transition frames, then harvest and screen.

### World map confirmed
Correct route: menu4 stable title → Start(10 held)/release → story options8 → Start(10)/release +60 frames → beginning menu map9 → A(5)/release +90 frames → world10 map transition → untraced120 frames then traced5 → world11 full world/round selector. World11.png verifies WORLD1 ten selectable rounds. No puzzle visited until next experiment completes. map9 gained1810 code bytes, world10 gained217, world11 gained447; state/current saved after each and validated. Current direct experiment12 selects world and first round with A, bounded transition then harvest; sourced RAM shortcuts queued for later worlds.

### Puzzle and generic data batch
puzzle12.png confirms initialized WORLD1 ROUND1 puzzle with Dana, ice, flames and timer; RAM $B4=0 and completion bytes$400..413 all zero. Thus sourced $B4 zero-based-round hypothesis remains plausible, not fully established. Current experiment13 exercises A, right, B, left with explicit releases from this clean puzzle snapshot.
Generic non-code complements accepted in banks2/3/4/5/7/9/11/12/13, 65033 new bytes, preserving previous data annotations. Existing code and every retained candidate batch checked: no conflicting code candidate in these banks. Evidence generic-bank-review.json, generic-consumer-refs.json, generic-review.md, generic-proposals.json. Claimed bank-level non-code role only; individual object formats/extents and consumer roles unresolved. Bank14's less clear packed content remains unknown. map.validate passed and state/current saved.

### Later-stage shortcut correction
late14 B4=99 was overwritten on A-confirm, producing original round1 (no newcode, not late visit). Local selector source establishes B4=10*B6+B5 at physicalC7DB..C7EB. Corrected experiment15 patches B5=9/B6=9 in clean selector and source-backed completion bytes400..413=[FF,C3]*9+[FF,43], then ordinary A confirm. Snapshot/patches retained; screen+actual fetch result pending. No arbitrary RAM brute force. Mechanics13 natural inputs gained648 code bytes and moved Dana; see mechanics13.png.

### Final round and static call continuation
boss16.png confirms initialized ROUND10-10 final puzzle after corrected selector patch; A/right/B representative mechanics exercised. Actual state is artificial from RAM edits, not natural final-round reachability. Final-stage trace yields only1 new code byte. Direct absolute JSR entry contracts yielded849 bytes then no new targets; bank-preservation proof over accepted callee flow yielded146 continuation bytes across four bounded batches (return-bank-proofs.json). No mapper-preserved return assumed without checking accepted code paths.
Current experiment17 (tool session75367) tests RAMAB=0 from clean final puzzle for clear/ending. Evidence source gate at physical1F49C and first-puzzleAB5 matching visible hazards; screenshot and fetch result pending. Existing large direct-log retained; future direct-summary-log records compact method/params/key summaries and candidates deduplicated. Disk ample; no deletion.

### Ending attempt / extra-round branch
Test17 wrote AB=0 from final puzzle: afterRAM confirms AB0 and $03 bit$10 set, but ending17.png still shows final puzzle after120 frames. This is an accepted artificial clear-state change, not a verified ending visit. Extra test18 now branches clean selector B5=9/B6=14 (global149) with30 completion bytes, confirms and exercises A/left/B. Need inspect initialized stage and actual roots before asserting hidden-round visit.

### Longer final-clear route outcome
ending19.png after bounded longer wait plus A/Start shows boss/TRY AGAIN, not ending. Confirmed distinct final boss/death state; AB0 alone insufficient for terminal route and natural hazard activity continued. Local win-gate decode additionally requires9B=0 before setting03bit1. experiment20 restores clean final puzzle and patches AB0 plus9B0 as a narrowed consumer-grounded test; no repeated blind waits. If still unsuccessful, ending remains attempted with concrete obstacle. Hidden extra-mode and edit/middle stage representative tests remain next.

### Narrowed terminal attempt ends, representative branches continue
ending20.png remains final puzzle afterAB0+9B0 and90frames; no new code. Edits accepted but terminal transition not observed. This scoped negative result concerns this shortcut and is not a claim that ending is unavailable. Do not repeat these patches unchanged; redirect should inspect full boss-clear/animation/transition state contract, especially caller/state around fixed-bank win gate and9B updates. Current count224137 classified/38023unknown (85.50%), code14888 data78177 image131072. Scenarios checklist updated through20 and explicitly marks final round/boss visited, hidden/ending attempted. Current middle21 tests selector4/4 (global44); edit/title-cheat branches follow.

### Middle milestone verified / interruption handled
Original experiment21 exited143 after transition+firstA; no result claimed. Snapshot-based replay21b uses untraced transition, traced representativeA/right/B: middle21b.png verifies ROUND5-5, distinct pipe network and multiple animated hazards. Runtime roots1617, newcode46bytes. This is successful artificial middle-world visit with initialized level, not mere stage-number edit. Current edit22 branches clean beginning menu using Down/Down/A to editor; title built-in cheat23 follows.

### Title cheat prerequisite / editor transition
Cheat23 from early title produced no visible unlock or code gain; RAM$500 decremented72→27 over45frames (and frame counter0E changed), indicating title countdown was still active during every press. This is no proof that sourced cheat is wrong. Corrected test25 will wait60frames from cheat23 snapshot before ten Select+B cycles; changed input-ready premise recorded. Edit22 only transition stars, no editor visit claimed; edit24 continues same snapshot with bounded settle and traced selection/navigation.

### Final branch robustness
edit22/24 only transition then black; editor not verified. Corrected menu branch26 will wait90 beforeDown/Down and inspect cursor beforeconfirming, rather than claim navigation succeeded. Cheat25 interrupted143 mid pulses; no negative gameplay result, no output checkpoint. Replay25b uses untraced readiness/input cycles and short traced result; source snapshot and exact button sequence preserved. Historic scripts remain and no artifacts deleted.

### Final representative mode checks
editmenu26.png independently verifies cursor at edit mode after readiness wait. editor27.png explicitly shows EDIT MODE star transition; reached correct mode but editable grid not yet visited. One bounded settle29 plus A/right/Select is planned. Title cheat25b completed after readiness; unchanged title and no persistent unlock diff, not proof of unavailable cheat. Local ROM ending text0x136C0 independently instructs Select+B10; final variant28 keepsSelect held throughStart and inspects nextmenu. No sixteen-press brute force or arbitrary RAM flag search.

### Final accepted batch / checkpoint frontier
Editor29b verified actual editable grid/palette (editor29b.png), withA/right/Select exercised and319 newcodebytes. Final direct-JSR closure added167bytes thenzero roots; independently proved return continuations39bytes thenzero roots. No further repetitive inputs planned. Retained-context audit:5724 unique physical opcode starts /15831 contextual roots; no fetched starts conflict with classified instruction boundaries. Preserved effective aliases and upgraded corroborated fetch provenance in3370 region updates, no byte-count gain; map.validate passed and state/current exported. Historical context sources linked in all-contextual-roots.json; root-boundary-review.json empty.
Current safe step: final maximal uniform-pattern complement then fresh pass-001 checkpoint running. scenarios.json and leads.json updated through final editor/middle/final visits and exact hidden/ending obstacles. Ordinary easy-gain handoff, not terminal investigation exhaustion; commentary then redirect can investigate residuals. All active runtime orchestrators ended; earlier broker/client process interruptions preserved, no live emulator dependency.

## Round1 disassembly pass completed — incomplete ROM

ROM classification: 85.79% (224919 / 262160 bytes classified; 37241 bytes unknown).

Internal kinds: Code 15515, Data 78332, Image 131072. Every classified region has evidence; 7621 regions, no missing structural evidence fields. Generic role annotations do not imply full semantic commentary. Exact unknown complement: analysis/round1/unknown-ranges.json; per-bank machine counts: classification-counts.json.

Fresh checkpoint **pass-001**: maps/pass-001.json; generated/pass-001/game.asm; analysis/pass-001-verification.json confirms ok=true and byte_identical=true. Final map SHA256 70f713ae623e7393f77a607b0224747050f5a3ad4802565ed56af0f2b615e18f; ROM SHA256 unchanged 1a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd. Internal store analysis/state.json and portable maps/current.json saved/validated before checkpoint. Raw baseline is separate historical evidence and not counted. Final constant-run review adds155 Static generic-data bytes.

| Physical bank | Code | Data (includes Image) | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 2742 | 680 | 4770 |
| PRG 01 | 1307 | 3588 | 3297 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 2258 | 159 | 5775 |
| PRG 07 | 0 | 8192 | 0 |
| PRG 08 | 3757 | 0 | 4435 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 1813 | 42 | 6337 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 0 | 113 | 8079 |
| PRG 15 | 3638 | 6 | 4548 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

Execution:5724 retained unique physical opcode starts /15831 contextual roots across natural/artificial scenarios, independently of structural classification. All retained per-scenario trace summaries aggregate_dropped=0; zero-capacity detail drops are intentional. Untraced waits/inputs are explicitly recorded and do not prove instruction coverage. Current-source readability/editorial review has not run.

Broad best effort verified title/story/menu/world selection, natural world1 puzzle controls, artificial middle5-5 pipes/hazards, artificial final10-10 mechanics and boss/TRY AGAIN, and editable grid/palette withA/right/Select. Hidden150 and ending attempted through grounded recipes, not verified; exact obstacles in scenarios.json, leads R1-L04/L05 and ram-contracts.md. No repeated failed method is proposed without a changed prerequisite.

Stopping reason: startup/normal representative inputs and supported static closures now yield negligible or zero newcode; direct-call and proven-return batches end atzero new roots. Distinct broad milestones tested. Remaining bank14/inline-dispatch/terminal/cheat questions need connected redirect investigation, not repeated gameplay or speculative classification. This is ordinary easy-gain exhaustion, not terminal-incomplete rejection review.

Toolkit finding: one confirmed NES-001 input documentation/API mismatch, workaround buttons arrays verified; analysis/toolkit-issues.md preserves commit/source evidence and impact. No toolkit edits. No live emulator/server process required; initial broker and interrupted experiments exited143; successful direct orchestrators ended normally, snapshots/routes retained. No archive/publish/delete performed. Disk about27GiB free; scratch136KiB, durable round1 evidence about400MiB, all preserved. Next phase **commentary**, then redirect; handoff analysis/round1/disassembly-handoff.md.

## Round1 commentary active
Prepared commentary/ from exact pass-001 using supported scripts/commentary.py (workspace run.py has no commentary subcommand). Frozen baseline preparation verifies byte identity; maps/state untouched. Full current-source readability phase active; manual instruction review banks0/1 recorded in analysis/round1/commentary/units.tsv. No handoff/redirect yet. Remaining source/frontier tracked in commentary/progress.md; final editorial acceptance audit reserved.

## Round1 commentary completed — current-source gate only

Input pass-001 unchanged (map/current/state/commentary frozen baseline hash70f713ae623e7393f77a607b0224747050f5a3ad4802565ed56af0f2b615e18f). Full currently classified source read and explained:7587 instruction fragments in249 meaningful routine/control units;33data+1CHR+151unknown intervals annotated. All7772 scaffold entries reviewed with source locations; no readability gaps. Descriptive bank-safe entry/branch names, RAM/hardware/field/constants, cinema overlays and meaningful algorithm/bank notes in commentary/source/game.asm.39 cross-bank symbolic calls checked against unanimous preserved effective views; source/coverage artifacts under analysis/round1/commentary/.

Fresh commentary/verification.json and retained final-verification.json confirm ok/byte_identical=true; game.asm SHA256c0a08298999bd3ca879403d215a6adc8f0d79585e9cee54d17212d69b58e5c57. reading-after.asm refreshed after final verification. Final editorial_audit remains pending for coordinator acceptance; no audit run. Source readability does not change classification224919/262160 (85.79%),unknown37241 or gameplay reachability. ROM unchanged.

Unresolved generic schemas, hidden/title selector, boss-clear/ending fullstate and packed bank14/inline consumers remain explicit in commentary/uncertainties.md; compact handoff analysis/round1/commentary-handoff.md. Existing confirmed toolkit NES-001/buttons workaround retained, no new toolkit issues found in commentary; no blocker/toolkit edits. No archive,publish,delete. Next coordinator phase redirect.

## Round1 redirect ongoing
Attempt analysis/redirect/round1-attempt01. Input pass-001 unchanged,224919 classified/37241 unknown; full commentary gate accepted. Research frontiers R1-L06 residual structural consumers, R1-L04 title selector prerequisites, R1-L05 boss-clear/script contract. No classification changes in this phase. See analysis/redirect/round1-attempt01/frontier.md.

## Round1 redirect complete — ordinary ready batch

Attempt: analysis/redirect/round1-attempt01; compact handoff handoff.md and structural-review.md. Input pass-001/current map/state unchanged SHA25670f713ae623e7393f77a607b0224747050f5a3ad4802565ed56af0f2b615e18f; ROM/source hashes confirmed in checksums.json. Accepted224919/262160, unknown37241 unchanged. Ready R1-L04/R1-L05/R1-L06; persistent leads append pass R1-redirect-01 and preserve old blocked attempts.

Proposed11135Code (861 actual-fetch Observed,10274Static) +20385StaticData =31520unique unknown bytes; zero conflicts. If accepted,5721 unknown remain across130 localized segments. Exact code/data proposals and current unknown complement/dispositions in attempt artifacts; this is not classification or terminal exhaustion. Connected masked dispatch families, shared helpers, nested direction/cell transforms, independent bank14DMC/other non-code tails and explicit reset/completion/hidden contracts investigated together. Independent disassembly next; no pending research/liveprocess.

Natural hidden unlock and ROUND11-1 mechanics verified after pre-latching Select before10B edges (oldroute89 vs threshold8A). Supported mode13 patch149 verified15-10 mechanics and bonus FINAL ROUND CLEAR. Sequenced AB0 then later9B0 (bit10 already set) verified actual monster arena/mechanics and main ending. Finalpage7 CompleteFF portrait and actual8196/8199 commit-loop fetches confirmed after28 explicit cinema waitcounter patches; artificial victory/acceleration retained. Scenarios/gameplay preserve old failed routes and exact new recipes. No full compatibility/natural victory claim.

No new toolkit issues; existing NES-001 workaround retained. No map/state/source/toolkit/ROM/archive/publish/delete changes. Source readability gate stays accepted; new disassembly requires fresh full current-source commentary. Final editorial acceptance remains pending at proper gate.

## Round2 disassembly active
Input pass-001 SHA25670f713ae623e7393f77a607b0224747050f5a3ad4802565ed56af0f2b615e18f; independently reviewing ready R1-L04/L05/L06 combined structural batch. One pass, new checkpoint pass-002. Commentary unchanged and must be fully preserved before next baseline preparation. Primary contracts and control/stack/bank contexts are reviewed separately from generated proposal consistency; decode every proposed instruction, verify Observed roots, data consumers/endpoints and conflicts before annotation. Frontier analysis/round2/frontier.md.

## Round2 disassembly completed — incomplete ROM

ROM classification: 97.82% (256454 / 262160 bytes classified; 5706 bytes unknown).

One pass; new31535classified bytes:11150Code (861actualfetchObserved/10289Static) and20385StaticData. Combined ready R1-L04/L05/L06 independently accepted31520unique bytes; overlap not doublecounted. Additional15Staticbytes204..219 are a local corrected mapper-call premise (E1ED/register7, view[0,5,14,15]), recorded in lead history. Existing classifications/annotations preserved exactly by ID/content. Structural evidence fields complete for all13446regions. Internal kinds {'Code': 26665, 'Data': 98717, 'Image': 131072}; provenance {'Observed': 12621, 'Static': 243833}. Exact complement and machine per-bank counts: analysis/round2/unknown-ranges.json and classification-counts.json.

Independent evidence: round2/structural-review.md;5756proposed instructions/6112effective views exact-decoded; every861Observedbyte has samePC/context actualfetch root. DMC29records coverbank14; sixcounted composites and46dispatch arrays checked with consumer/domain and independent endpoints. Generic data uses inspected consumers/patterns/neighbors; no whole schema or natural selection asserted.40retainedroot files show no Data fetch conflicts. Annotation/validation results retained; no speculative classification or root-only inference.

Fresh **pass-002**: maps/pass-002.json; generated/pass-002/game.asm; analysis/pass-002-verification.json confirmsok=true/byte_identical=true. MapSHA25678357a899e5808a0ce87851f7baa576da3a6124edd4329d59546d031ac1a6f9a; ROM unchanged. map.validate then map.save/export completed.

| Physical bank | Code | Data (includes Image) | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 6174 | 1143 | 875 |
| PRG 01 | 3756 | 3630 | 806 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 4870 | 1583 | 1739 |
| PRG 07 | 0 | 8192 | 0 |
| PRG 08 | 4018 | 3993 | 181 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 1926 | 6234 | 32 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 0 | 8192 | 0 |
| PRG 15 | 5921 | 198 | 2073 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

Execution union separately:6314retained unique physical ROM opcode starts/17312contextual roots; natural/artificial recipes remain in analysis/scenarios.json and redirect evidence. No new gameplay runs/replays this pass: retained broad progression includes naturalhidden11-1, artificial15-10/boss/endingfinalpage7. Structural classification is independent of reachability. Full current-source readability must run for new checkpoint; prior commentary tree unchanged, sourceSHA256c0a08298999bd3ca879403d215a6adc8f0d79585e9cee54d17212d69b58e5c57. Next commentary worker must preserve entire old commentary tree before preparing changed baseline. Final editorial gate remains pending.

Stopping: supported connected dispatcher/data/reset/cinema batches reviewed fully and accepted, including narrow useful mapper continuation. Residual5706bytes remain localized mixedcode/data, variable-pointer, cooperative-stack and postmapper contracts. Saved residual-ledger retains130precorrectionsegments; use fresh exactcomplement and remove204..219. Fixed-task continuations are a grounded future per-call mapper/return-summary avenue, not exhausted/dead. Ordinary easy-gain handoff, no terminal exhaustion assessment.

Toolkit: existing confirmedNES-001 input documentation mismatch; buttons-array workaround, no blocker. No new toolkit issues found. See analysis/toolkit-issues.md. No toolkit/commentary/ROM/archive/publish/delete changes. Disk27GiBfree; scratch136KiB; evidence bounded/local. Compact handoff analysis/round2/disassembly-handoff.md. Next phase commentary, thenredirect.

## Round2 commentary active
Entire previous commentary tree preserved at analysis/round-2/commentary-previous-pass-001 with SHA256 manifest. Current map pass-002; full source readability underway; final editorial audit pending. Frontier analysis/round2/commentary/frontier.md.

## Round2 commentary completed — current-source readability gate

Pass-002 classification remains256454/262160 (97.82%),5706 unknown; map/state unchanged SHA25678357a899e5808a0ce87851f7baa576da3a6124edd4329d59546d031ac1a6f9a. All13575 scaffold entries have current reviewed source locations. All13351 classified instruction fragments explained through249 valid prior+144 added code units, plus61 added data units (454 meaningful units). All129 residual unknown intervals have exact boundary/contract notes; no pending readability ranges.

Entire previous commentary tree preserved at analysis/round-2/commentary-previous-pass-001 and checked against its per-file SHA256 manifest. Final old unit-catalog reuse preserves corrected identities and boundaries. Revised19 changed old dependencies, mechanical families and data contracts throughout current source; no fabricated game meaning or unrestricted mapper/stack assumptions. Shared BIT/indirect symbols and grid-span queue/state prose corrected after coordinator review.

Fresh commentary verify ok=true/byte_identical=true at sourceSHA2566df33796e965d422daece180cbd7753d5f607f67e6d98dbb15152497a0717535; reading-after refreshed. Reports/coverage/catalog/identities analysis/round2/commentary/. Compact handoff analysis/round2/commentary-handoff.md; questions commentary/uncertainties.md. Final editorial_audit pending; no final audit or ROM-complete claim. No runtime, classification, toolkit, archive/publication/deletion changes. Existing confirmedNES-001 workaround remains/no blocker; no new toolkit issues found. Next separate phase redirect.

## Round2 redirect active
Unique attempt analysis/redirect/round2-attempt01; pass-002 checkpoint unchanged. Grounded per-call mapper/normal/nonlocal/cooperative summaries and local mixed boundaries; see frontier.md. Research only.

## Round2 redirect completed — combined Static proposal
Attempt analysis/redirect/round2-attempt01. Inputpass-002 map/stateSHA25678357a899e5808a0ce87851f7baa576da3a6124edd4329d59546d031ac1a6f9a andsourceSHA2566df33796e965d422daece180cbd7753d5f607f67e6d98dbb15152497a0717535 unchanged; ROMhashunchanged. Proposed4926Code+777Data=5703uniqueStaticbytes,0accepted. Current256454classified/5706unknown remains; ifcombinedaccepted,3unknownbytes6037/11105/124076. ReadyR2-L01/R2-L02; appendonlyhistoryretained. Exactcurrent129intervalcomplement andperproposaldispositionledger saved.

Groundedcooperative stack/bankresume, percallmapping/normalandnonlocalreturns, localRAMdestinationproducers, mode/handler/palette/object/queuecontinuations and independentmeaningfultask/math/inline-dispatch/ringbuffer/IRQcontracts. Patterneddata after practicalconsumer/neighborinspection uses genericDatawhereoriginalschema unknown. Preserveddiagnosticcounterexamples: broadmode-reentry context false,threecountedCHRinlinebarriers,twomistypedmanualroots corrected. Finalpartitioncheck noinstructionoverlap/noCodeDataoverlap;476resolveddirectcontroledges/zerointeriororDataconflicts. Primarycontracts/decodes and source unchanged. AllcurrentproposalsStatic; noexecution/naturalreachability claims.

Ordinarycoherentbatchhandoff,notterminalexhaustion. Remainingthreeisolatedopcodes actualcode/dataambiguity; primaryreviewinresidual-review.md. Namedproductiveconnectedandindependentavenuescovered, nofirstlead stop. Nextdisassemblyindependentreview,fullcurrent-sourcecommentary,redirect; finaleditorialpending. No newtoolkitissuesfound; existingNES-001confirmedbuttonsarrayworkaround/no blocker. Disk26GiBfree,attempt39MiB. Compacthandoff analysis/redirect/round2-attempt01/handoff.md.

## Round3 independent disassembly complete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete: rounded100.00% does not establish whole-ROM completion with3unknown bytes. R2-L01 verified4926StaticCodebytes/2478starts; R2-L02 verified777StaticDatabytes/31ranges. Total5703unique newly classifiedbytes. All256454priorclassifiedbytes/annotations retained exactly. Code views2918 freshlydecoded; independent477directedges havezeroData/interiorconflicts. Exact role/callingprecondition review: round3/structural-review.md; primary-decodes.json,decoded-proposals.json,data-review.json. No unqualifiedmapper/normalreturn assumption; threeisolated6037/11105/124076bytes remain ambiguousNOP/RTSversusliteral.

Freshpass-003 verifiedbyteidentical: maps/pass-003.json, generated/pass-003/game.asm, analysis/pass-003-verification.json. Map/stateSHA25639d918a2cfc2eab3902701b90d670d939e0619d83d9eca76388df36516429653. ROM unchanged; map.validate/save/export complete.

| Bank | Classified | Unknown |
|---|---:|---:|
| Header | 16 | 0 |
| PRG 0 | 8191 | 1 |
| PRG 1 | 8191 | 1 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 8192 | 0 |
| PRG 9 | 8192 | 0 |
| PRG 10 | 8192 | 0 |
| PRG 11 | 8192 | 0 |
| PRG 12 | 8192 | 0 |
| PRG 13 | 8192 | 0 |
| PRG 14 | 8192 | 0 |
| PRG 15 | 8191 | 1 |
| CHR 0 | 8192 | 0 |
| CHR 1 | 8192 | 0 |
| CHR 2 | 8192 | 0 |
| CHR 3 | 8192 | 0 |
| CHR 4 | 8192 | 0 |
| CHR 5 | 8192 | 0 |
| CHR 6 | 8192 | 0 |
| CHR 7 | 8192 | 0 |
| CHR 8 | 8192 | 0 |
| CHR 9 | 8192 | 0 |
| CHR 10 | 8192 | 0 |
| CHR 11 | 8192 | 0 |
| CHR 12 | 8192 | 0 |
| CHR 13 | 8192 | 0 |
| CHR 14 | 8192 | 0 |
| CHR 15 | 8192 | 0 |

No runtime replay thispass. Reused representative normal/artificial progression: naturalhidden11-1, artificial15-10,boss,endingpage7terminal fetch, existing gameplay/scenarios and roots. No useful connectedcontinuation deferred: supported local contracts/data/helperbatch reviewed through productivepaths; isolatedbytes have no discriminatingentry/reference producer. Static code role independent of actual caller. Fullcurrent-source commentary is nextphase; existing entirecommentarytree unchanged and sourceSHA2566df33796e965d422daece180cbd7753d5f607f67e6d98dbb15152497a0717535. Nextcommentary worker must preserve entire oldtree before changedbaseline. Finaleditorial gate pending.

Toolkit: existingconfirmedNES-001 inputdocumentation mismatch only, verifiedbuttons-array workaround/no blocker. No new toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit,ROM,commentary,archive,publish/delete modifications. Disk26GiBfree; scratch136KiB; localbounded evidence. Compacthandoff round3/disassembly-handoff.md.

## Round3 commentary active
Preserved entire prior commentary tree and per-file manifest under analysis/round-3/history/commentary-pass-002-20261210 before changed baseline preparation. Same-phase frontier: analysis/round3/commentary/frontier.md. No readability completion claim.

## Round3 commentary current-source gate complete

All15958 scaffold entries reviewed;15829 code fragments explained (13351 retained+2478 added),617 meaningful units (454 retained+132code+31data). Complete current-source naming/prose and exact conditional mapper/scheduler/stack/RAM/helper contracts;17initial+40further changed dependency summaries refreshed. E437 immediate-return versus E438 ring writer distinction propagated to staged actor/grid/undo calls and six new Stage labels. Three Unknown bytes6037/11105/124076 retain concrete code/data alternatives; classification remains incomplete262157/262160 despite rounded100.00%.

Fresh source793a8e6fa542a337b6a26b0e08bd3a0d706be9c554c0f94a9854fab82b681d77 verifies byte-identical; reading-after refreshed afterward. Exact coverage/catalog/verification/identity artifacts in analysis/round3/commentary/. Entire25-file prior tree and intact moved original verified against per-file manifest under analysis/round-3/history/. ROM/map/state/frozenpass003baseline identities match. No pending readability ranges. Final editorial_audit pending/no audit. No new runtime/redirect/toolkit/map/classification/archive/publication/delete changes. Existing NES-001 workaround/no blocker; no new toolkit issues found (analysis/toolkit-issues.md). Compact handoff analysis/round3/commentary-handoff.md.

Round3 final wording correction: E437 movement tail now says stage arguments, without implying a write. Fresh verification/read and location inventory repeated; final sourceSHA25657202d7a10715bd6d23c1a202963bcbaf16c798342f1996514a7d87cf7710ae6. This supersedes793a8e6f; gate complete, finaleditorial pending.

## Round3 redirect — terminal incomplete recommendation, coordinator review pending
Research-only unique attempt `analysis/redirect/round3-attempt01/`: exact map complement remains262157/262160 classified, threeUnknown6037(bank0CPU9785EA),11105(bank1CPU8B51RTS),124076(bank15CPUE49CRTS). Proposed/accepted0; no ready leads, empty pass recorded without altering lead outcomes. Input pass003/map-state39d918a2cfc2eab3902701b90d670d939e0619d83d9eca76388df36516429653; source57202d7a10715bd6d23c1a202963bcbaf16c798342f1996514a7d87cf7710ae6 unchanged. Readability617units/no gaps complete; byte-identical verification retained, finaleditorial pending/no audit.
Reassessed primary unknown-decodes and pointer-pattern proposal against refreshed source; strongest8B51unused-handler claim considered separately from eight-live-case claim. Fresh3517bank-context directedge audit finds no residualtarget; literalword audit disambiguates9785operand coincidences and unrelated8B51packedData. Combined positive constraints remain compatible with isolatedopcode versusliteral alternatives, not enough for classification. Compact TERMINAL rejectionreview contains exactclaims,actualnegative scopes,competinginterpretations andspecific insufficiency; coordinator must inspect before accepting stop. No useful supported continuation/test identified, no arbitraryforcing/unchangedreplay. Full evidence/reproducible audit/unknownledger/identities/handoff retained inattempt. ROM,map,state,source,checkpoint preserved. No newtoolkit issues found; existingNES-001workaround/no blocker. Disk26GiBfree/scratch136KiB; no liveprocess,archive,publication,toolkitedit/deletion.

## Final current-source editorial acceptance

Targeted final acceptance completed, four stale classification-gap comments corrected and matching summaries refreshed. Fixed missing reviewed-unit links for15304 Code fragments using existing physically covering catalog units;617unique meaningful units retained. Supported audit exited0 with15958reviewed regions,15921unit occurrences, editorial_audit=true,ok=true,byte_identical=true; reading refreshed and independently checked. SourceSHA2561bc80fe267cb7655bf76aeb0862ca430494fb9c43cb457cff3a007b403f620b1. Handoff analysis/final-editorial-handoff.md; findings commentary/editorial-audit.md; preserved first audit rejection analysis/final-editorial/initial-audit-failure.json. No classification/ROM/toolkit/archive/publication changes. Terminal-incomplete262157/262160 with3Unknown bytes unchanged. No new toolkit issues; NES-001 workaround/no blocker. No live process.


## Coordinator terminal handoff — justified incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Accepted terminal redirect after direct inspection of rejection reasoning, primary source/raw bytes and reference audit scope; coordinator-rejection-review.md records the assessment. Unknown6037/11105/124076 remain, no ready leads or useful supported next test on current premises. This is workflow termination, not whole-ROM classification completion or blocked work.

Final current-source editorial audit passed:15958 reviewed regions,617 unique units (15921 repeated audit occurrences), byte-identical source1bc80fe267cb7655bf76aeb0862ca430494fb9c43cb457cff3a007b403f620b1 and refreshed reading copy. Four stale comments and physically contained existing unit links repaired; original audit failure retained. Checkpoint pass-003/map-state39d918a2cfc2eab3902701b90d670d939e0619d83d9eca76388df36516429653 unchanged. Final-editorial-handoff.md/editorial-audit.md/current-audit.json retain evidence.

Archive document-selection contract inspected; archive-options.json and archive-document-selection.md account for every unrecognized Markdown, preserving unique results/handoffs. No archive executed, cleanup/publication/workspace deletion/toolkit edit performed. All local evidence retained. Terminal-handoff.md and coordinator-completion-audit.md provide final scope and verification. No live phase/experiment remains. Existing toolkit NES-001 has verified workaround/no blocker.

Final coordinator verification completed successfully: analysis/current-audit.json all_checks_pass=true. Independently confirmed exact nonoverlapping coverage/residuals, unchanged ROM/current/frozen checkpoint identities, all baseline/pass fidelity reports, current final-source audit/hash/reading, full reviewed unit containment/source locations, no ready leads, every phase handoff, progression evidence links and complete archive Markdown accounting (36 explicit final/historical documents,11 redundant scaffolds/duplicates omitted,0 unrecognized). All workers and verification processes completed. Orchestration objective complete at justified terminal-incomplete handoff; ROM classification remains incomplete with3Unknown bytes. No archive or cleanup executed.


## User-authorized final Manual fallback disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is the internal-map classification total under the explicit user-directed batch exception. Evidence-backed structural classification remains 262157 bytes; the final 3 bytes are Manual generic Data fallback, not evidence-backed code/data proof. Whole-ROM evidence-backed structural completion is therefore not claimed. Exact pre-edit Unknown complement was independently computed from every physical map byte: [6037,6038), [11105,11106), [124076,124077). No explicit Unknown regions existed. Three bytes meet the user-authorized <=10-byte gate; a complement above 10 would have blocked this operation.

Physical6037 (PRG0 CPU$9785, $EA),11105 (PRG1 CPU$8B51, $60),124076 (PRG15 CPU$E49C, $60) retain isolated code-versus-literal ambiguity and unknown meaning. The previous rejection review remains valid history: ../redirect/round3-attempt01/rejection-review.md. No new research, runtime replay or evidence was performed. Supported map.annotate created three one-byte Data regions with Manual provenance, confidence0, explicit user-directed fallback comments and no invented execution views. Prior15955 regions were independently compared and preserved exactly. No reachability or execution coverage gain is asserted.

Counts: Code31591; Data99497 (including3Manual fallback); Image131072; Unknown0. Header16 classified; every physical PRG0–15 and CHR0–15 bank8192 classified/0Unknown. Detailed per-bank kind counts: classification-counts.json. Unknown code/data decision remains in these three fallback bytes despite map Unknown count0.

Supported configured release API validated, saved analysis/state.json and exported maps/current.json. New checkpoint pass-004-manual-fallback validated and rebuilt byte-identically (ok=true,byte_identical=true): maps/pass-004-manual-fallback.json, generated/pass-004-manual-fallback, analysis/pass-004-manual-fallback-verification.json. Current map/state/checkpoint SHA256699a8df2090181bb0db2740156a1faed550b4d4fbb06e977e3224758b299b9a5. Input hash39d918a2cfc2eab3902701b90d670d939e0619d83d9eca76388df36516429653 preserved in pre-fallback-state.json and historical pass003. ROM SHA2561a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd unchanged. Supported calls/results retained in supported-api.json; bounded reproducible worker script apply-fallback.py.

Next sequential phase: full current-source commentary. Existing commentary is the prior pass003 version and was not altered by this worker; preserve historical editorial acceptance and refresh changed-baseline prose so fallback is explicit rather than presented as new structural evidence. Then coordinator final audit. No commentary/audit/archive/publish/toolkit modification/deletion performed here. Existing toolkit NES-001 input documentation mismatch has verified workaround and no blocker; no new toolkit issues found (../toolkit-issues.md). Free disk26GiB, scratch136KiB; no live server remains.



## Pass004 independent final review complete

ROM classification:100.00% (262160/262160 bytes classified;0Unknown). Exactly262157 bytes evidence-backed plus3 explicitly user-authorized Manual generic Data bytes6037/11105/124076; their code-versus-literal roles and meanings remain unresolved. This is not whole-ROM evidence-backed structural proof or new reachability/execution coverage.

Full inventory inspected independently:15958 reviewed scaffold entries exactly partition262160 physical bytes;617 unique meaningful reviewed units and15921 repeated unit occurrences; every Code fragment physically contained by an existing reviewed unit; all source locations valid; no pending readability ranges. Sound prior617-unit review credit retained. Map/prose fallback records agree on one-byte Data/Manual/confidence0 and preserve explicit uncertainty.

Targeted actual prose/instruction review checked seven prior continuation/exit corrections. Two additional defects repaired: stale editor confirmation wait-gap wording now describes the task-stack continuation past the classified separate palette tail; transform summary now distinguishes immediate FCF4 RTS from the separate FCF5 working continuation. Repeated review/catalog summaries synchronized; line counts, instructions, labels, operands and physical boundaries unchanged. Findings in commentary/editorial-audit.md. All prior audit/verification/review/source findings preserved in final-review/prior-*.

Supported python3 /root/romatlas/scripts/commentary.py audit . --json exited0:ok=true,byte_identical=true,editorial_audit=true,reviewed_regions=15958,reviewed_units=15921. It performed fresh verification and refreshed reading-after.asm; independent reading expansion comparison passes. Evidence final-review/{audit-output,audit,verification,independent-coverage}.json.

SourceSHA2565132c879005551721a77a72751a3424e26cff088168903717f00d750ff8866b5; map/state baselineSHA256699a8df2090181bb0db2740156a1faed550b4d4fbb06e977e3224758b299b9a5; ROMSHA2561a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd; readingSHA256b5747ad8c121638c76a7b15be376fa040b59d519ee28b0bec066755fd16a2c3f; auditSHA256cb19485d720f22584496b27871e44198f4582a84e9e5a9a772c43b1e05b8af59; reviewSHA25669794bd4d56bfcbeb2e8b870b203695bb4cb2ce37428bb4f24e9158b3ec50454.

Conditional mapper/task-stack/RAM helper contracts and unresolved game meanings remain explicitly documented. No further structural research, ROM/map edits, toolkit changes, runtime replay, archive, deletion or publication. ExistingNES-001 workaround remains; no new toolkit issues found. Free disk26GiB/scratch136KiB. Final review complete; no live audit process remains.


## Batch final coordinator acceptance — complete with Manual fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Evidence-backed262157 bytes and user-directed Manual Data fallback3 bytes remain separately reported. Exact ranges6037..6038,11105..11106,124076..124077 (exclusive ends), prior ambiguity and explicit user authorization retained in batch-final/fallback-record.md; no new structural proof or semantics claimed.

Sequential disassembly/commentary/final-review workers completed. Fresh pass-004-manual-fallback byte-identical checkpoint mapSHA699a8df2090181bb0db2740156a1faed550b4d4fbb06e977e3224758b299b9a5. Full current-source readability reconciled15958 reviewed entries/617 meaningful units. Independent final editorial review repaired two further prose defects after seven earlier stale-gap repairs and one predicate correction; strict supported audit exited0 with ok/byte_identical/editorial_audit=true and15921 unit occurrences. Final sourceSHA5132c879005551721a77a72751a3424e26cff088168903717f00d750ff8866b5; reading copy matches.

Coordinator current-state verification exited0/all22 checks pass in current-audit.json: exact zero complement, exact Manual fallback, prior regions unchanged, checkpoint/frozen identities, complete review/unit containment, current audit/hash/fidelity and complete archive Markdown selection (50 documents,11 omitted duplicates,0 unrecognized). archive-options.json retains fallback record and all final conclusions/handoffs. Prior terminal-incomplete conclusions preserved as history. No required work or live process remains; no blocker. No archive execution, cleanup/deletion, publication, toolkit edit or ROM change. Existing NES-001 workaround/no blocker; all evidence remains local.
