# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect001 contracts01

Combined ready batch from pass-001/commentary a70286bf; no classifier edits. Password validator and immutable origins resolved; supported artificial Route16/AREA F/Cobra/ending/CAST visits. Stage assets, complete31-root object vector/parser batch,18-state Cobra family, collision responses,11-mode IRQ chains,9-state map callbacks and3-kind/5-state triggers inspected. Candidate union60981bytes, independent acceptance pending. Compact evidence/limits: handoffs/round-001-redirect.md; detailed observations/primary artifacts: redirect/r001-contracts-01. Prior failures preserved and localized; no terminal exhaustion/rejection review required for this ordinary ready batch. Next: independent disassembly then full current-source commentary and redirect.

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

## Round003 commentary incremental evidence

Same-phase continuation required; full source gate not complete. New bank7 source routines/data are documented in round-003/commentary-bank7-{notes.tsv,units.json,data.tsv,data-units.json}; physical rebase/archive details in round-003/commentary-rebase.json. Reviewed3585newCode+2623newData bytes; effective views, secondary-list and descriptor semantics, stack contracts, score versus visual-effect distinction, camera/previous-world/face-player helpers and child phase wrap recorded in buildable source.29unknownbytes remain unknown with explicit local reasons. Remaining exact source inventory/ranges/context and group IDs are in round-003/commentary-remaining.json. No new ready redirect lead or toolkit issue; pending semantic uncertainties stay in this commentary phase. Latest verification byte-identical, local reading copy refreshed; map/state/ROM unchanged.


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

## Final pass004 outcome

Workflow reached justified terminal incomplete after current-source commentary, primary-backed residual rejection review and final editorial audit. ROM classification99.99%:393206/393232 classified,26unknown15ranges. Final exact residuals, perbank counts and evidence are round-004/classification-summary.json; final outcome/verification/hashes in handoffs/terminal-handoff.md and current-audit.json. No actionable lead remains; no whole-ROM completion claimed.
