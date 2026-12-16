# Disassembly progress

Round 001, current_phase=disassembly, input_checkpoint=initialized, output_checkpoint=pending. Verified baseline established: [baseline-verification.json](baseline-verification.json), byte-identical raw rebuild; not structural classification.

Live session: filesystem RPC bridge `analysis/scratch/rpc.py`, exec session 57310. Server is configured binary via `python3 run.py serve`. Sandbox forbids Unix sockets, so request/response files are used. No ROM modifications. Startup accepted 25 frames (bounded 180-frame request timed out at 10 seconds), mapper context [10,11,14,15], 1254 executed start addresses including RAM execution at $0300. RAM execution does not identify ROM upload origin. Classification pending inspection/discovery. No toolkit issue yet established.

Title G.I. Joe: The Atlantis Factor, title frame1107 with durable snapshot. New Game Start2f/release/180f frame1289. scenarios.json records routes. Initial map saved/validated/exported: 38 Code ranges 1826 bytes, header16, vectors6, CHR262144. ROM classification: 67.13% (263992 / 393232 bytes classified; 129240 bytes unknown).

World map reached naturally frame2259 (intro advanced by A+Start bursts); first A and right tests left map displayed. Up30f then A30f now testing supported map input. Trace5f at2260 retained new roots in contexts-intro.json, later-stage password hypotheses recorded gameplay.md. Initial verified checkpoint pass-001-initial, classification remains263992 bytes.

Up30f/A30f/release90f activated first route, frame2538 General Hawk character/equipment menu, banks[12,13,14,15]; A30f/release120f selected character but remains menu. Consolidated1505 accepted contexts: additional1347 Observed Code bytes in58 ranges (observed-contexts-all.json, observed-annotation-batch.json). Total265339 bytes classified,127893 unknown; static3173 code total combines1826 Static and1347 Observed. No RAM upload-origin claim.

Character menu interaction: frame2538 A30/release120, Start30/release90 ->2808; Down2/release10/A2/release90 ->2912 cursor DECIDE; A30/release120 testing decision. Strong concrete later-game lead remains password-grid RAM contract; avoid arbitrary stage edits until identified.

Static continuation from1505 accepted startup/worldmap roots added810 Code bytes in39 ranges; static-roots-{0,900}.json records bounded traversal and indirect barriers physical116203,129514. Map saved/validated/exported; checkpoint pass-001-consolidated byte-identical. Total266149/393232 classified,127083 unknown (67.68%). Character menu cursor DECIDE persists after A30; testing B confirmation rather than more A trials.

Menu solved: DECIDE builds party; END starts mission. From3182 DECIDE three Down3f/release3f selects END; A3f/release120f ->3323 Route01 briefing. Relevant screenshots endmenu.png/endmenu-a.png. First action transition now underway.

Natural Route01 action3446; Right+A+B20f traced, Right+B180f untraced ->3646 screenshot shows movement and scrolling; clean/action durable snapshots and2KiB RAM dumps retained. Later-game shortcut practical attempt now restores title1107, Down3f/release3f/Start3f/release60f to password UI; no arbitrary RAM edits.

Password shortcut attempt: cleanUI1176, A3/release3=Bcell1;Right3/A3 moves Bcell2;clean restore B3/release3 also Bcell1. Internal2KiB diff does not establish14-entry storage. No arbitrary patch. Concrete leads R001-password-contract, R001-indirect-dispatch, R001-ram-upload saved leads.json. Action/password observed consolidation ongoing.

RPC bridge interrupted at14:15: daemon57310 parsed a partially-written request and exited (local bridge error, no toolkit finding). Last durable state was pass-001-consolidated. Saved6200 accepted action/password contexts in observed-contexts-action-password.json preserve fetch evidence. Recovery daemon3406 explicitly map.load analysis/state.json; parser retries incomplete JSON and atomically publishes responses. Existing waiting map.annotate offset105236 resumes once; remaining script will save. Earlier in-memory additions before105236 were lost and will be deterministically recomputed from saved roots against recovered map, without replay or duplicating regions. Queued write-trace failed start-emulator-first on recovered empty emulator; recipe remains available from password snapshot.

Recovery complete: original337 intended action/password ranges6747 bytes; recovered continuation initially saved270759 classified; reconciliation restored104 lost ranges2137bytes, final272896 classified. map.validate/save/export succeeded and pass-001-recovered byte-identical. All6200 saved contextual roots reconciled; no replay. Bridge3406 remains live, emulator not yet started.

Practical noncode inspection:54 maximal uniform PRG runs3221bytes classified Static generic Data; exact bounds,adjacent16bytes,conflicting-region check and available nearby discovery references in uniform-inspection.json. Broader stage-data matrices in banks0-5 deliberately not whole-bank classified without further bounded role/boundary inspection. Password write trace recovered1f:5231writes,capacity2000,dropped3231,aggregate_dropped0; retained tail RAM$B4 dominates,so no grid storage contract established. Hypothesis only: PPU-backed password editor, investigate bank10$9000 DB22/DB59 consumers; no patch performed. Final static continuation batch from6200 preserved action/password roots in progress.

## Round001 disassembly handoff — pass completed, ROM incomplete

ROM classification: 71.32% (280445 / 393232 bytes classified; 112787 bytes unknown).

Final checkpoint: [pass-001-verification.json](pass-001-verification.json), [map](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm). Internal [state.json](state.json), portable [current.json](../maps/current.json). Map validate, fresh ca65 generation and whole-file byte-identical rebuild passed; input SHA256 remains85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1. No toolkit edits/downloads/publication/archive/deletion.

Totals:15058 Code,3243 Data (header16,vectors6,generic uniform3221),262144 CHR Image. Provenance272351 Static and8094 Observed bytes. All793 classified regions have nonempty evidence; readable source editorial completion is delegated to commentary and is not claimed here. Header16 and all CHR262144 classified; all112787 residual bytes are PRG. Exact180 unknown intervals and per-bank counts: [classification-summary.json](round-001/classification-summary.json).

| PRG 8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 334 | 334 | 7858 |
| 1 | 0 | 322 | 322 | 7870 |
| 2 | 0 | 400 | 400 | 7792 |
| 3 | 0 | 295 | 295 | 7897 |
| 4 | 0 | 468 | 468 | 7724 |
| 5 | 0 | 829 | 829 | 7363 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 1207 | 0 | 1207 | 6985 |
| 8 | 0 | 0 | 0 | 8192 |
| 9 | 110 | 208 | 318 | 7874 |
| 10 | 545 | 208 | 753 | 7439 |
| 11 | 35 | 0 | 35 | 8157 |
| 12 | 3697 | 0 | 3697 | 4495 |
| 13 | 2969 | 68 | 3037 | 5155 |
| 14 | 4196 | 43 | 4239 | 3953 |
| 15 | 2299 | 52 | 2351 | 5841 |


Evidence: validated reset$F336 with effective banks[0,1,14,15]; accepted bank-aware roots and conservative static successors; mapper effects and indirect barriers retained. Final static action/password batch264 ranges4328bytes (static-action-roots-*.json/static-action-annotation-batch.json). Generic uniform54 maximal runs3221bytes checked with adjacent bytes, conflicting classification and available references; [uniform-inspection.json](round-001/uniform-inspection.json). Broader repeated stage matrices remain unclassified pending practical bounded slice/consumer review; lack of exact semantics is not a veto. Vector evidence typo corrected to little-endian NMI$F3C1,reset$F336,IRQ$F9CF.

Execution separate: 6200 saved contextual fetch roots; distinct physical instruction starts {'ram': 167, 'rom': 4897}. [observed-contexts-action-password.json](round-001/observed-contexts-action-password.json) survives bridge restart. RAM$0300 execution does not establish ROM upload origin. Classification uses8094 Observed bytes plus supported Static paths; it does not claim all Code bytes observed or complete gameplay coverage. Detail-drop counts are intentional capacity limits; startup summary aggregate_dropped0, recovered password summary aggregate_dropped0. Final original trace aggregate summary lost in bridge crash; saved paged roots retained.

Gameplay: title G.I. Joe: The Atlantis Factor; natural intro/worldmap, Route01 character/equipment selection, briefing, temple action,20f traced Right+A+B and180f movement/melee. END menu item starts mission after party selection. Password UI reached via supported title menu; edit/move confirmed. Exact press/release/frame routes and screenshots/snapshot paths in [scenarios.json](scenarios.json), sourced controls/password hypotheses in [gameplay.md](gameplay.md). Later areas/bosses/ending were not visited: practical published near-final password shortcut attempted, but grid storage/validation contract unresolved. No arbitrary RAM edits or register jumps made. These milestones remain deferred to redirect contract research rather than long repetitive early play.

Lead outcomes ([leads.json](leads.json)): R001-password-contract open with clean snapshot and bounded Write trace;1f captured5231writes,2000 retained tail dominated RAM$B4,so no input-array proof. Hypothesis: editor may use PPU nametable; inspect bank10 CPU$9000 and fixed consumers DB22/DB59, then filter out hot$B4 and establish safe queue/UI contract before shortcut. R001-indirect-dispatch open at physical116203,129514 and new59197; roots preserve effective contexts. R001-ram-upload open (origin proof absent). R001-stage-data-matrices open for larger supported generic-data slices in banks0-5. R001-late-game-progression open with near-final sourced password and Route01 snapshots. No failed lead is blindly repeated; no terminal exhaustion review or whole-ROM completion claimed.

Stopping scope: one productive first disassembly pass consolidated startup, distinct action/password systems, static continuations and obvious uniform noncode gains. Further broad progression needs the specific password/stage initialization contract; larger matrix slices/indirect domains need redirect investigation. Coordinator should run full current-source commentary, then redirect on these concrete questions.

Recovery: local bridge daemon57310 failed parsing a half-written request; no toolkit bug. Restart3406 explicitly loaded last checkpoint; original337 intended action/password ranges6747bytes plus104 restored missing intervals2137bytes reconciled against saved roots. Recovered checkpoint then final pass001 verified. Live daemon3406 holds final map and emulator at password1177 after imported clean snapshot; durable snapshots are authoritative. Bridge now retries partial requests and atomically publishes responses. Scratch420KiB; round evidence42MiB;25GiB disk free. [toolkit-issues.md](toolkit-issues.md): no toolkit issues found.

## Round001 commentary active

current_phase=commentary, round=001, input_checkpoint=pass-001, output_checkpoint=pending. Prepared frozen baseline and independent commentary/source using configured toolkit; preparation verified byte-identical. Full current-source review in progress: 15058 Code,3243 Data,262144 CHR,180 unknown intervals. No classification changes. All current readability pending until source edits, inventory, fresh verification and refreshed reading copy complete.

Round001 commentary batch: all127 contiguous code review units now have durable manually inspected algorithm/format/state explanations (analysis/round-001/commentary-units.tsv), applied to all736 Code fragments. Added1179 bank-resolved routine/control symbols and180 RAM/field symbols plus mapped PPU/APU/controller/MMC3 ports. All54 uniform Data runs reuse the original bounded boundary/reference investigation; header/vectors/CHR storage explained and all180 unknown intervals annotated honestly. Fresh commentary verify passed whole-ROM byte identity (source hash3c679eda2a103ba199dd581a0062e5088ad4535a34cb4ce03a57a04981b727c7). Output review remains active: checking shared scratch roles, multi-entry subroutines and branch-name clarity before marking review complete and refreshing reading copy. No classification edits.

## Round001 commentary handoff — readability complete, ROM incomplete

current_phase=commentary, round=001, input_checkpoint=pass-001, output_checkpoint=commentary source a70286bf2e4638a5f2799a72e6062b66586129a8dd159ae9f47048981ec46445. Full current-source scope reviewed:736Code15058bytes,56Data3243bytes,CHR262144bytes;all180unknown intervals112787bytes explained. All973scaffold entries/127meaningful units reviewed,zero pending readability gaps. Final editorial/archive audit stays pending. Fresh whole-ROM byte-identical commentary verification passed after final source edits; reading-after refreshed. See handoffs/round-001-commentary.md,round-001/commentary-scope-review.json,commentary/progress.md and uncertainties.md. No structural/state/map edits. Strong clarified research lead: PPU$18B7 ->$300bytes RAM$0300..$05FF then RAM execution; exact CHR-ROM source still needs immutable mapping proof. No toolkit issues found; no toolkit changes/downloads/publication/archive/cleanup. Coordinator owns redirect; worker source writes complete.

## Round001 redirect active
current_phase=redirect, input_checkpoint=pass-001, input_commentary=a70286bf2e4638a5f2799a72e6062b66586129a8dd159ae9f47048981ec46445. Attempt analysis/redirect/r001-contracts-01. No state/map/source changes. Selected connected batch: PPU readback origin/password UI validation and supported later progression; independent batch: patterned stage-data banks0..5 and unresolved dispatch control contracts. Evidence policy read; no failed method inherited. Research ongoing, not exhausted.

Redirect001 checkpoint contracts01: supported password UI arrays/validator (runtime0528 exactchecksum0), immutable source315E->CHR381294 and745bytebody plus overlapping768bytecopy, nextuploadedbitstream progression consumer3447. Artificial initialized Route16 visited/mechanics and AreaF entered through corrected graph node11/route16completionbit; specific exit-trigger camera patch accepted ->COBRA COMMANDER screen. Independent collision callbacks, IRQ state chains and stage-data generic proposals investigated; researchonly, map/state/source unchanged. Proposals include1117new fetched /1270staticcandidate bytes (overlap), stagegeneric46504bytes awaiting disassembly independent review. Attempt remainsactive, boss/ending exploration and leadpackaging next.

## Round001 redirect handoff — combined ready batch

current_phase=redirect_complete_ready, round=001, input_checkpoint=pass-001, output_checkpoint=research r001-contracts-01; coordinator owns independent disassembly next. Accepted classification unchanged:71.32%,280445/393232classified,112787unknown. Candidate unknown union60981bytes=55570Data+5395Code+16Text; zero cross-kind/accepted-map overlaps; not accepted gain. Exact180interval ledger refreshed,51806currentlyunknownbytes have no proposal. Allfive prior avenues materially improved, new object-stream andCobra-state leads added, histories preserved. Supported lateRoute16/AREA F/Cobra/ending/CASTcredits visits recorded asartificial. All18boss states,11IRQ target pairs/chains,3trigger kinds/5transition states investigated beforehand-off. Immutable upload origins and mixedCHR role correction separate fromunsupportedCPUuploadviews. See handoffs/round-001-redirect.md andredirect/r001-contracts-01/{observations.md,proposal-union-summary.json,handoff-checks.json}. ROM/source/state/map unchanged;statecmpcommentaryphase1,mapvalidatepassed; sourcea70286bf2e4638a5f2799a72e6062b66586129a8dd159ae9f47048981ec46445, priorfreshbyteidentityvalid. One documented toolkitmissingfeature NES-UPLOAD-001,0confirmed/suspectedbugs,no blocker. No terminalexhaustion claim; finaleditorialgate pending. Workerceasesresearchwrites afterfinalcheck.

## Round002 disassembly active
current_phase=disassembly, round=002, input_checkpoint=pass-001, output_checkpoint=pending pass-002. Independent review of redirect001 supported batch: check physical unknown complement/conflicts, decode exact Code boundaries/effective bank slots, review consumer/format evidence and independently recalculate object records; then annotate supported slices with distinct Static/Observed provenance. Review proven mixed CHR containers separately. Reuse initialized later/boss/ending visits without unchanged replay. Preserve historical commentary and investigation; ROM incomplete.

## Round002 disassembly handoff — pass complete, ROM incomplete

current_phase=disassembly_complete, round=002, input_checkpoint=pass-001, output_checkpoint=pass-002. Coordinator owns next full current-source commentary; no terminal exhaustion claim.

ROM classification: 86.83% (341426 / 393232 bytes classified; 51806 bytes unknown).

Independent accepted gain60981bytes=55570Data+5395Code+16Text; all seven ready leads verified within supported scope. All2525 candidate instruction starts independently checked for exact full-opcode boundaries/effective physical bank slots; no accepted-map overlap or cross-kind conflict. Independent object parser reproduced282roots/905records/7785vector-record bytes. Primary consumers/listings and noncode boundary samples reviewed; see [review-notes.md](round-002/review-notes.md), [independent-review.json](round-002/independent-review.json), [accepted-regions.json](round-002/accepted-regions.json), [data-boundary-survey.txt](round-002/data-boundary-survey.txt). No legal-decode-only code entry accepted.

Current structural totals:20453Code,63177Data,16Text,257780Image. Code provenance9387Observed/11066Static. Selected CHR upload containers4364bytes corrected from Image to Data without fabricated execution views or changed classified total. Residual CHR image evidence no longer claims exclusive graphics. Header16 and CHR262144 remain classified; all51806unknown bytes are PRG, exact 132 intervals in [classification-summary.json](round-002/classification-summary.json).

| PRG bank | Code | Data | Text | Classified | Unknown |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 1962 | 21 | 0 | 1983 | 6209 |
| 8 | 0 | 0 | 0 | 0 | 8192 |
| 9 | 1199 | 321 | 0 | 1520 | 6672 |
| 10 | 931 | 226 | 0 | 1157 | 7035 |
| 11 | 298 | 158 | 0 | 456 | 7736 |
| 12 | 4467 | 232 | 0 | 4699 | 3493 |
| 13 | 3069 | 68 | 0 | 3137 | 5055 |
| 14 | 4623 | 256 | 0 | 4879 | 3313 |
| 15 | 3904 | 171 | 16 | 4091 | 4101 |


Verification: internal map.validate passed; maps/current.json exported; fresh unique [pass-002-verification.json](pass-002-verification.json) confirms configured ca65/ld65 generation/rebuild whole-ROM byte identity. Map SHA256ad09ec9809a3aaedd67bb49649315f9ec2b35ea678b7eccb2f287e72a23ece20. ROM SHA256 unchanged85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1. Checkpoint [map](../maps/pass-002.json), [source](../generated/pass-002/game.asm); old commentary/source preserved for later rebase. Full new-source readability/editorial completion pending.

Gameplay review reuses saved supported artificial Route16 movement/jump/attack, AREA F, active Cobra/projectiles, ending/CAST; exact input/patch/budget/context/snapshot recipes remain in [scenarios.json](scenarios.json) and redirect001 primary evidence. No unchanged replay, natural boss defeat or full compatibility claim. All three trigger kinds/five interaction states,18boss states and11IRQ mode chains are accepted as coherent connected batches with inline-data barriers. No outstanding later-game milestone is left unattempted merely due to manual difficulty.

Lead outcomes: R001-password-contract verified corrected fourteen-cell encoding/checksum/runtime checkpoint; R001-ram-upload verified immutable origins and supported Data workaround; R001-stage-data-matrices verified six-bank generic assets without stronger schema claims; R001-indirect-dispatch verified collision/IRQ/map/trigger batches; R001-late-game-progression verified saved initialized late/boss/ending visits; R001-object-placement-streams verified fullbank6 plus fixed parameters/size slices; R001-cobra-object-states verified full18-state family and shared death through8A24. Histories preserved in [leads.json](leads.json).

Deferred useful research: independent actor descriptor/entry contracts for bank9 A57C and bank7 after8A24 and other unknown program banks; additional CHR upload/audio families need exact source/count/effective mapping; local map A107..A113 and fixed FFF0..FFFA remain ambiguous. Missing facts concern new coherent contracts, not mandatory natural callers. Supported connected ready batch is exhausted; no fixed byte quota or exhaustive game sweep imposed. Next full current-source commentary then redirect, not final terminal exhaustion.

Toolkit: no new issues found this pass; existing [toolkit-issues.md](toolkit-issues.md) contains one missing feature NES-UPLOAD-001,zero confirmed/suspected bugs,no blocker. Separate configured server session used because old local bridge did not respond; bounded unsuccessful client stopped, no toolkit defect inferred. Server closed after durable save. No toolkit changes, ROM changes, downloads, deletion, publication or archive. Disk approximately25GiB free,scratch432KiB; all historical evidence preserved.

## Round002 commentary active
current_phase=commentary,round=002,input_checkpoint=pass-002,output_checkpoint=pending. Preserved entire prior commentary in round-002/commentary-pass-001; physical rebase and full current-source readability active. No structural changes.

## Round002 commentary handoff — full current-source readability complete

current_phase=commentary_complete,round=002,input_checkpoint=pass-002,output_checkpoint=commentary source c9e19e4468660daecc7cb63b057b4d83756d8f3f0079a7074039b28710d82855. ROM classification remains86.83%=341426/393232,51806unknown; no map/state changes. All3521current scaffold entries/270meaningful units reviewed (127reused+114new code+29format/program),zero pending readability ranges. All42newcode intervals5395bytes covered; full current Code20453/Data63177/Text16/Image257780 and132unknown boundaries assessed. Previous complete commentary preserved round-002/commentary-pass-001, frozen before unchanged. New collision/boss/IRQ/map/trigger mechanics and mixed CPU-upload sources are explained in buildable source; data containers avoid invented global schemas or unsupported execution views. Existing selected-origin/trigger/IRQ claims updated from new evidence; source symbols checked against physical contexts and opcode boundaries. Fresh final whole-ROM byte-identical verify passed and reading-after refreshed after last source edit; ROM/map hashes unchanged. See handoffs/round-002-commentary.md, round-002/commentary-scope-review.json, commentary/progress.md and uncertainties.md. Lead outcomes: accepted connected families now readable; independent actors/other upload-audio families/local ambiguous tails remain existing redirect questions, not skipped commentary. Final editorial audit pending for terminal acceptance. No toolkit edits/new issues, ROM edits, download, publication, cleanup/deletion or archive execution. Worker writes cease; coordinator owns subsequent redirect.

Round002 redirect in progress from pass-002 (current-source commentary complete). Attempt analysis/redirect/r002-contracts-01; map/state/source unchanged. Independent descriptor dictionary and actor callback/state contracts under active static review. Bank9 A57C is not assumed entry: descriptor type29 points A57D, tableA581. Full observations/frontier will remain in attempt directory.
Round002 redirect active checkpoint: actor and independent packed/UI/audio/projectile source continuations now produce46642candidate newbytes (Static proposals only, pending independent disassembly). Research attempt observations updated with exact methods, conservative mapper contexts and next upload-role/residual boundary tests. Accepted map/state/source unchanged.

Round002 redirect research complete, ready combined batch from pass-002. Accepted341426/393232, unknown51806 unchanged. Proposed51777newbytes (34045StaticCode/17732StaticData), plus3816Image->Data exact upload-role bytes; zero overlaps,295configured decode groups validated. If accepted29unknownbytes remain. Four ready leads persisted; exact132interval ledger and final manifests in analysis/redirect/r002-contracts-01. Compact handoff analysis/handoffs/round-002-redirect.md. No terminal exhaustion claim; coordinator next owns independent disassembly review and new-source commentary. Map/state/source/ROM hashes unchanged.

## Round003 disassembly active
current_phase=disassembly, round=003, input_checkpoint=pass-002, output_checkpoint=pending pass-003. Independent review of redirect002 combined batch: localized alternate entries checked by field/control/stack contracts, exact corrected roots80FB/B31C/E51E and A57Ccollision terminator/A57Dentry distinguished; fixed dynamic slots remain null. Data pattern/consumer/boundary review supports generic noncode without universal schemas. Fresh configured decoder/context checks and annotation underway; residual29bytes remain ambiguous. No gameplay replay required on unchanged broad progression evidence.


## Round003 disassembly handoff — pass complete, ROM incomplete

current_phase=disassembly_complete, round=003, input_checkpoint=pass-002, output_checkpoint=pass-003. Separate full current-source commentary/rebase next; prior commentary/source/history preserved.

ROM classification: 99.99% (393203 / 393232 bytes classified; 29 bytes unknown).

Accepted51777newbytes=34045StaticCode+17732StaticData; four ready leads verified: R002-independent-actor-contracts, R002-other-upload-audio-contracts, R002-source-continuations, R002-sprite-containers. Exact physical union has zero conflicts; fresh configured218decodegroups cover15765instruction starts34045bytes with independently checked opcode lengths/context. Local mechanical alternate entries and descriptor/callback/control contracts reviewed beyond decoder legality. Corrected80FB/B31C/E51E, A57Cterminator/A57Dentry andEECCdata boundaries independently corroborated; mapper/inline-data barriers retained. Additional3816previouslyclassified CHRImage bytes corrected to exact Data upload containers; unsupported uploadedCodeviews not invented. See [review-notes.md](round-003/review-notes.md), [independent-decodes.json](round-003/independent-decodes.json), [accepted-regions.json](round-003/accepted-regions.json), [classification-summary.json](round-003/classification-summary.json).

| PRG bank | Code | Data | Text | Classified | Unknown |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 5547 | 2644 | 0 | 8191 | 1 |
| 8 | 6307 | 1880 | 0 | 8187 | 5 |
| 9 | 6593 | 1595 | 0 | 8188 | 4 |
| 10 | 6986 | 1206 | 0 | 8192 | 0 |
| 11 | 320 | 7872 | 0 | 8192 | 0 |
| 12 | 7655 | 536 | 0 | 8191 | 1 |
| 13 | 6538 | 1650 | 0 | 8188 | 4 |
| 14 | 7784 | 405 | 0 | 8189 | 3 |
| 15 | 6768 | 1397 | 16 | 8181 | 11 |

Structural totals {'Data': 84725, 'Code': 54498, 'Text': 16, 'Image': 253964}; Code provenance {'Static': 45111, 'Observed': 9387}. Header16/CHR262144 classified; remaining29bytes are all PRG in16ranges. Exact residual identities in classification-summary: thirteen isolated RTS, bank13BD99..BD9C, fixedC928..C92B andFFF0..FFFA. Retain unknown where opcode/parameter alternatives cannot be distinguished; no naturalcaller universal prerequisite or invented filler purpose. Redirect002 residual review remains valid/local. No concrete additional easy gain beyond reviewed connected batch; defer only new independent entry/consumer/format constraints at these exact fragments.

Verification: internal map.validate ok; state saved/current exported; [pass-003-verification.json](pass-003-verification.json) confirms fresh configured ca65/ld65 whole-ROM byte-identical rebuild. Map/state SHA25683c52f7f0d575b36698f9fcccb6560563727933da3b9e98e77b41378055641d4; ROM SHA256unchanged85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1. Prior commentarysource SHA256c9e19e4468660daecc7cb63b057b4d83756d8f3f0079a7074039b28710d82855 unchanged. Full new source readability/editorial gates pending.

Broad gameplay checklist reviewed/reused from scenarios.json/gameplay.md: artificial initialized Route16 mechanics, AREA F, Cobra/projectiles, ending/CAST previously exercised with durable routes/snapshots; no changed evidence warrants unchanged replay. No natural final defeat/full compatibility claim. No toolkit edits/new issues; existing [toolkit-issues.md](toolkit-issues.md) has NES-UPLOAD-001 missing feature,zero bugs/no blocker. Server closed after durable saves. Disk24GiBfree/scratch436KiB; no cleanup/deletion, ROM changes,downloads,publication or archive execution.

## Round003 commentary active

current_phase=commentary,round=003,input_checkpoint=pass-003,output_checkpoint=pending. Entire previous commentary preserved locally at analysis/round-003/commentary-pass-002 before physical rebase. Original before/ remains frozen. Unchanged physical source/review retained; newly classified intervals and changed CHR dependencies pending. Full current-source readability gate remains active.

Round003 commentary incremental checkpoint: current_phase=commentary,status=interrupted_resume_required,round=003,input_checkpoint=pass-003,output_checkpoint=pending. Reviewed new bank7 groups0..30:3585Code+2623Data bytes,107new meaningful units; sound prior270units retained.29unknown bytes explained without classification changes. Remaining187Codegroups31..217/30460bytes and102Dataregions/18925bytes (including3816CHRrole-change bytes) remain pending. Exact identities/context are in round-003/commentary-remaining.json. Full readability INCOMPLETE; coordinator must resume THIS phase, not redirect. Latest verify byte-identical/read refreshed; editorial audit pending. No new lead/toolkit issue or forbidden changes.


## Round003 continuation checkpoint — bank8 complete, same commentary phase

Reviewed all bank8 new source: groups31..59,6307Code bytes and25Data regions/1880bytes,161 meaningful units. Combined bank7/8 new scope9892Code+4503Data/268units, retaining270 prior units for538distinct units. Source explains mask-state objects, trajectory programs, two fighter families, guarding/timed shooters, three encounter state machines and their child/projectile/render/collision/animation formats. Full readability remains INCOMPLETE:158Codegroups60..217/24153bytes,77Dataregions/17045bytes. Exact physical/context frontier in analysis/round-003/commentary-remaining.json; next bank9 pending DataA000 and A57C, then CodeA57D/group60. No redirect handoff or scope waiver.

Dependency corrections in source: E384 Y integration, E361 both-axis integration, DCEC horizontal distance clamp, C5F7 high-byte multiplication, E185 explicit-slot initialization versus E157 free-slot allocation, E16B nonlocal initialization skip, and bounds carry-set rejection. Corrected63zero-page references that accidentally used descriptor-offset constant names instead of Scratch0D/Scratch10; no encoded value changes. ActorHealth used consistently in new bank8 damage consumers; guard projectile05EE sign-bit reuse explained.

Fresh final batch verify passed byte-identical after source corrections; reading-after refreshed. SourceSHAa61b89a93976d91266814fd7aff27e49952d69bf290b85e7f5f338c5fd85a930. Map/stateSHA83c52f7f0d575b36698f9fcccb6560563727933da3b9e98e77b41378055641d4 and ROM unchanged. Review source locations refreshed; final full-source dependency/no-backlog assessment and editorial acceptance pending. Historical mutation scripts are evidence, not replay instructions. No new toolkit issue/lead or prohibited changes.


Round003 bank12 checkpoint (same commentary phase; incomplete): retained781 earlier reviewed units and added57 meaningful units covering groups121..150 (3248 Code bytes) and5 Data regions (304 bytes). Current838 distinct reviewed units; cumulative new coverage24611 Code+18591 Data bytes across568 new units plus270 retained. Bank12 service dispatch/session setup, health/progression/retry/nonlocal stack paths, party selection and preview, three timed reward callbacks, circle-profile/terrain-filtered tile collection, audio continuations and moving-platform/player-state dependencies now have source explanations and symbols. Corrected stale audio/platform prose claiming continuations unclassified. The alternate party preset is1/1/2 (not the normal screen path). Exact pending67 Code groups151..217=9434 bytes and24 Data regions2957 bytes in analysis/round-003/commentary-remaining.json; next physical106748 CPUA0EC bank13 context[12,13,14,15] (confirm JSON before editing). Fresh verification byte_identical=true; reading-after refreshed; sourceSHAb5621852a0fdeb5a1f85891eba5eaf5a85e87cd00d4ad0d083825e08ce06a492. Map/state unchanged; no structural or ROM edits. Full dependency/gap review and fixed-helper stale-prose cleanup still pending. Do not advance redirect or claim successful commentary handoff.


Round003 bank13 checkpoint, interrupted for context; resume SAME commentary phase. Banks12/13 now covered through Codegroup173. Added114 meaningful units since the bank11 handoff:6657 Code+1886 Data bytes. Current895 distinct reviewed units=270 retained+625 new; cumulative new review28020 Code+20173 Data bytes. Bank12 covers session setup/retry/health/progression, party screen/preview, reward effects, circular terrain tile-list mechanics and audio/player continuations. Bank13 covers movement/attack/environment state continuations, camera bounds, clipped special-charge rectangle, four item constructors, category dispatch, terrain effects, oriented/stream motion helpers and ten-slot secondary projectiles. Named actual mechanics and documented nonlocal stack exits, packed-field reuse and caller domains. Resolved affected old statements claiming audio/platform/item handlers remained unclassified. Unknown29bytes unchanged. No uploaded Code views were created.

Exact remaining:44 Codegroups174..217=6025bytes plus12 Dataregions1375bytes, all enumerated in analysis/round-003/commentary-remaining.json. Next group174 physical114960..114964 CPUC100, fixed banks[null,null,14,15], four NOP continuation bytes. Continue fixed14/15, pending Data, then whole-current-source gap/dependency assessment including old fixed-helper prose and any contradictory reviewed summaries. This is not a successful commentary handoff and must not advance redirect. Fresh verify byte_identical=true; reading-after refreshed; sourceSHA4a85309b302fe60041a306559f7a6252567e22fc2ec327239c35ccc4750e31bd. Map/state independently unchanged SHA83c52f7f0d575b36698f9fcccb6560563727933da3b9e98e77b41378055641d4. Worker ceased writes at this checkpoint.


## Round003 fixed14 partial checkpoint — same commentary phase

Full current-source readability remains INCOMPLETE. Resume fixed-bank group189 physical118205..118756 CPUCDAD, context[null,null,14,15]. Exact remaining29 Codegroups189..217=5372bytes and10 Dataregions1353bytes are in analysis/round-003/commentary-remaining.json. Then perform the whole-current-source gap/dependency assessment, including old fixed-helper contradictory prose. Do not advance redirect or claim successful commentary handoff. Final terminal editorial audit remains coordinator acceptance.

This worker added28 meaningful units covering groups174..188=653Codebytes and two Dataregions22bytes. Current923 distinct reviewed units=270 retained+653 new; cumulative new coverage28673Code+20195Databytes. Fixed14 now explains additional delay entry, zero-tile screen clear, nametable queue wrappers/retry, counted palette copy, fade-in/out/range helpers, decimal formatting, byte mixer/high-product and repeated-ADC helper, mirrored terrain sprite entry, partition-exhaustion stack path, secondary camera edge path and metatile replacement. Callback tableC962 has three entries in order: ordinary camera update, quarter-speed scrolling, secondary horizontal scroll. Corrected corresponding old claims that table/strategy continuations remained unclassified.

Concrete cautions: C92B's CMPF0 makes its following BMI unreachable at that entry; valuesF0..FF subtractF0 and toggle nametable bit1. Do not describe it as a general signed wrap helper. C63C repeated ADC clears carry only before the loop, so overflow feeds subsequent additions; it is not general unsigned multiply. C5F2 supplies range+mixed-byte high product; C5F7 is an alternate prepared-factor entry used by older callers and still needs a meaningful entry label/comment as part of dependency cleanup. Palette fade out uses five passes and leaves live colors darkened while clearing only the accumulated fade amount; C588 darkens indices13..24 and A atC5A1 is an exclusive end index. Keep mapper/CPU context and scratch reuse explicit.

Fresh final verification byte_identical=true; reading-after refreshed. Current sourceSHAca993a9f920abc88a6c08dc998311f4118716b941eea6fab3808895618c3a06b. Map/state independently unchanged SHA83c52f7f0d575b36698f9fcccb6560563727933da3b9e98e77b41378055641d4; ROM unchanged. Source locations refreshed. Incoming handoff preserved at analysis/round-003/commentary-fixed14-entry-handoff-before.md, containing prior banks12/13 details and links to earlier history. Current batch scripts apply-fixed14a.py and apply-fixed14b.py are historical hash-guarded evidence; NEVER replay them or older non-idempotent mutation/rebase scripts. A source label placement initially caused a rebuild mismatch and was corrected before successful final verification; current source supersedes script-era placement. No structural map/state/ROM/toolkit changes, downloads, publication, archive execution, cleanup/deletion or uploaded Code views. NES-UPLOAD-001 remains. Worker ceased writes at this checkpoint.


Round003 fixed14c coherent batch saved; SAME commentary phase remains incomplete. Groups189..196 now have meaningful background edge, mutable-terrain bit/queued replacement, stage pointer/header, CHR background/palette row and guarded PPU readback contracts. Added28 units including the prepared-factor C5F7 entry and two Data formats19bytes; current951 units. Fresh verify byte_identical=true and reading-after refreshed; sourceSHA12091358fab8582abf4e1c5de9d1187a5724f98d9b46f0c34b7c314b95f1d9dc. Source/map/ROM identity preserved; no new toolkit issue. Remaining21 Codegroups197..217 and8 Data regions plus whole-source dependency/readability assessment. Continue same phase; no successful handoff claimed. Incoming handoff preserved at analysis/round-003/commentary-fixed14c-entry-handoff-before.md.


## Round003 commentary current-source scope complete

All218 new Codegroups and new/changed Data now reviewed; final continuation covered29groups5372Codebytes and10Dataregions1353bytes with117 added meaningful units. Current1040units=270retained+770new; cumulative new34045Code+21548Data bytes. All3743 scaffold entries and1040 units are reviewed with summary/source, no pending frontier or known readability backlog. Exact remaining JSON is empty. Full-source dependency/gap assessment: analysis/round-003/commentary-scope-assessment.md. Corrected old continuation prose/summary conflicts, C962 callback order, C5F7 prepared-factor entry and seven-byte stage-trigger container interpretation; fixed99 resolvable fixed-bank call operands. Field/variable/constant names preserve values; uncertain mechanics and generic tails retain honest limits. Final editorial audit remains pending for coordinator acceptance.

Fresh verify byte_identical=true; reading-after refreshed; sourceSHAbe57fd2697e3d575506d93f7aa70140603306ae9edb2917df40916fa5c407fb9. Map/stateSHA83c52f7f0d575b36698f9fcccb6560563727933da3b9e98e77b41378055641d4 and ROM unchanged. Classification remains29 Unknown bytes, separate from complete current-source readability. Existing NES-UPLOAD-001 missing feature remains with supported local Data workaround; no new toolkit issue/blocker. No map/ROM/toolkit changes or prohibited actions. Incoming handoff and uncertainties preserved uniquely before rewriting. Scripts are historical; current source supersedes corrected script-era details. Worker ceased writes at successful commentary handoff.

## Round003 redirect — corrected three-byte ready proposal

Input pass-003/current-source readability complete. Attempt analysis/redirect/r003-residual-01 recomputed exact29byte/16range unknown ledger and inspected decisive residual primary/current source. Corrected priorC928 missing-consumer premise: fixedC876 ADC $C928,Y, SpriteLayer0/1/2 writers, three allocation arrays and OAM alignment establish04/04/6C as three cursor strides. New ready leadR003-sprite-partition-strides proposes3StaticData bytes117048..117051; accepted0, current classification393203/393232 (99.992625%) unchanged. Independent review required. If accepted26unknownbytes15ranges remain.

Other avenues continued in same phase: target/target-minus-one rawPRG encodings adjudicated against physical context and existing consumer formats; no additional root. ResidualRTS/BD99/FFF0 dispositions localized in ledger/observations. Broad gameplay evidence reviewed without replay; no new toolkit issue, existingNES-UPLOAD-001 nonblocking. ROM/map/state/source hash guards unchanged (identity-before/after). leads pass/history updated; ready handoff analysis/handoffs/round-003-redirect.md. This is an ordinary ready handoff, not terminal exhaustion or orchestration completion. Worker ceased writes.


## Round004 disassembly — pass complete, ROM incomplete

current_phase=disassembly_complete; round004; input_checkpoint=pass-003; output_checkpoint=pass-004. Exactly one bounded disassembly pass.

ROM classification: 99.99% (393206 / 393232 bytes classified; 26 bytes unknown).

Independently verified R003-sprite-partition-strides and accepted3StaticData bytes117048..117051, fixedbank14 CPUC928..C92B, labelOamPartitionCursorStrides. Exact immutable direct ADCconsumer, SpriteLayer0/1/2 assignments, parallel three-cell OAM arrays, four-byte alignment and independent code barriers distinguish this from the concrete unofficial-code alternative. Natural reachability/observed read remains unclaimed. Corrected old no-consumer premise while retaining history. Connected consumer/helpers were already classified; no further unsupported enlargement. [Review](round-004/review-notes.md), [immutable bytes](round-004/immutable-review.hex), [accepted annotation](round-004/accepted-region.json), [exact totals and residual complement](round-004/classification-summary.json).

| PRG bank | Classified | Unknown |
|---:|---:|---:|
| 0 | 8192 | 0 |
| 1 | 8192 | 0 |
| 2 | 8192 | 0 |
| 3 | 8192 | 0 |
| 4 | 8192 | 0 |
| 5 | 8192 | 0 |
| 6 | 8192 | 0 |
| 7 | 8191 | 1 |
| 8 | 8187 | 5 |
| 9 | 8188 | 4 |
| 10 | 8192 | 0 |
| 11 | 8192 | 0 |
| 12 | 8191 | 1 |
| 13 | 8188 | 4 |
| 14 | 8192 | 0 |
| 15 | 8181 | 11 |

Header16/CHR262144 classified. Structural totals {'Data': 84728, 'Code': 54498, 'Text': 16, 'Image': 253964}; Code provenance {'Static': 45111, 'Observed': 9387}. Residual26bytes/15ranges are13isolatedRTS, bank13BD99threebytes and fixedFFF0tenbytes; exact physical identities and values in classification-summary.json. Existing primary-backed residual ambiguity remains localized, no speculative classification or terminal exhaustion claim. Future commentary/redirect and coordinator review remain necessary phases.

Internal map.validate passed, state saved and maps/current.json exported. Fresh configured release generation and ca65/ld65 rebuild [pass-004-verification.json](pass-004-verification.json) byte_identical=true. Map/state SHA2569a20b45f106b0b35eeb33378fb500bdd45ca155744f988d79c6925bf150509cc. Prior commentary/source completely untouched SHA256be57fd2697e3d575506d93f7aa70140603306ae9edb2917df40916fa5c407fb9; retain all1040reviewed units for next commentary rebase and explain new table/resolve old no-consumer gap prose then. ROM unchanged SHA25685933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1.

Reviewed/reused successful Route16/AreaF/Cobra/projectile and ending/CAST artificial initialized broad gameplay evidence in scenarios.json/gameplay.md; no unchanged startup/replay or natural final defeat claim. Existing [toolkit-issues.md](toolkit-issues.md) NES-UPLOAD-001 missing feature remains nonblocking with supported Data workaround; no new toolkit issues. No toolkit changes, ROM edits/downloads, archive execution, cleanup/deletion or publication. Disk24GiBfree/scratch436KiB. Worker server closed and ceased writes after durable handoff.

## Round004 commentary active

current_phase=commentary, round=004, input_checkpoint=pass-004. Entire prior commentary retained at analysis/round-004/commentary-pass-003. Narrow physical rebase changes only the three-byte Unknown-to-Data interval and connected OAM prose/names. Reusing1040 sound units; frozen before/ retained. Verification and full scope assessment follow.

## Round004 commentary complete

current_phase=commentary complete, round=004, input_checkpoint=pass-004, output_checkpoint=pass-004 commentary. Full current-source gate:3743 reviewed entries,1041 reviewed units;1040 retained and one table added. No pending classified range or readability gap. Three-byte physical117048 table and OAM dependencies corrected; CPU alias and physical label remain distinct. Fresh byte-identical verification passed; reading copy refreshed. SourceSHA ea15cd7382a00ce05b2de4f84f64a73205e7e439f458f76260597c64f4e023c1. Scope: analysis/round-004/commentary-scope-assessment.md. Map/state/ROM unchanged.26 bytes remain structurally unknown; final editorial audit reserved for coordinator.

## Round004 redirect terminal incomplete — coordinator review pending

current_phase=redirect terminal assessment, input/output_checkpoint=pass-004 unchanged. Current readability gate accepted3743entries/1041units; fresh pass004 byte-identical verification reused, no source change. Recomputed exact complement393206/393232=99.99338812711072%,26unknownbytes/15ranges. Attempt analysis/redirect/r004-residual-01 retains identity hashes, exact ledger/neighbors, current source primary and compact rejection-review.md. Proposed0/accepted0 bytes; no added/updated lead IDs; leads.json pass history records empty result. No empty disassembly/commentary cycle proposed.

Independent primary-based challenge reviewed each isolatedRTS, splitBD99suffix and fixedFFF0 claims against actual negative scopes and strongest competitors. New concrete base+8bit-index consumer superset scan resolved six hits as instruction-operand coincidences, no supported consumer; narrow negative scope documented. No useful revised inference/test survives; coordinator must inspect rejection-review before terminal acceptance. Final editorial audit remains pending, no goal-complete claim. Saved broad Route16/AreaF/Cobra/projectile/ending/CAST routes reviewed, no unchanged replay. Map/stateSHA9a20b45f106b0b35eeb33378fb500bdd45ca155744f988d79c6925bf150509cc; sourceSHAea15cd7382a00ce05b2de4f84f64a73205e7e439f458f76260597c64f4e023c1; identity-before==after. ROM/toolkit/source/map/state untouched; no downloads, publication, archive execution, cleanup or deletion. NES-UPLOAD-001 remains known/nonblocking. Disk24GiB free; scratch436KiB.

## Coordinator terminal assessment accepted — final acceptance pending

Round004 redirect primary-backed rejection review independently inspected under evidence-policy.md; see handoffs/coordinator-terminal-review.md. No useful corrected inference/test survives for26bytes/15ranges; terminal incomplete stopping rationale accepted, not whole-ROM completion. Current-source readability complete; targeted final editorial acceptance/audit, freshverification and final document accounting remain. Goal active; no archive execution/cleanup/publication.


## Pass-004 final editorial acceptance complete

current_phase=final editorial acceptance complete; input/output_checkpoint=pass-004 unchanged. Separate targeted judgment and supported fresh audit passed:3743 reviewed scaffold entries,1041 distinct meaningful units/4061 per-entry associations, no pending readability/review gap. Corrected stale uncertainties link/status and real inventory contract defects (4784 source-root paths;3020 missing spanning-routine associations, all fully covered). Source unchanged; no semantics invented. See analysis/handoffs/final-editorial-acceptance.md and commentary/editorial-audit.md; pre-final materials preserved locally.

Fresh configured-release audit ok=true, byte_identical=true, editorial_audit=true; reading-after.asm refreshed. SourceSHAea15cd7382a00ce05b2de4f84f64a73205e7e439f458f76260597c64f4e023c1; current map/state/frozen baseline SHA9a20b45f106b0b35eeb33378fb500bdd45ca155744f988d79c6925bf150509cc; ROM unchanged. Classification remains393206/393232,26unknownbytes15ranges, terminal incomplete. NES-UPLOAD-001 nonblocking; no new toolkit issue. Coordinator owns goal completion/archive-options/final handoff; no archive execution, publication or cleanup. Worker ceased writes.

## Terminal coordinator handoff — workflow complete, ROM incomplete

current_phase=terminal_handoff,round=004,input_checkpoint=pass-004,output_checkpoint=pass-004. Required rejectionreview accepted after primaryevidence inspection; final editorial/inventory audit passed and fresh rebuild byte-identical. ROM classification:99.99% (393206 / 393232 bytes classified;26 bytes unknown). Exact15range residuals, current-source readability3743regions/1041distinctunits, verification/hashes, no actionable leads and final limits in handoffs/terminal-handoff.md. analysis/current-audit.json independently checks all current invariants. Archive document contract inspected and archive-options.json finalized with complete Markdown accounting; no archive execution, cleanup/deletion or publication. Orchestration terminal justified incomplete; whole-ROM classification remains incomplete and may reopen only on concrete new evidence/method or explicit reassessment.
