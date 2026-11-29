# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 01 disassembly (in progress)
Verified baseline established (analysis/baseline-verification.json). MMC1, 16 physical PRG 8 KiB banks and 32 CHR 4 KiB banks. Static reset discovery and normal splash/title runtime captured under analysis/round01. Live frontier: title after startup; stage-selection/progression contract under investigation. Zero-capacity trace detail retains aggregates; drops are intentional detail drops, aggregate_dropped=0. Initial 180-frame request timed out after 92 frames; subsequent 65 and 240 frame routes completed. Two durable snapshots retained locally. Classification/checkpoint work is in progress; do not treat baseline raw export as classified.

Interim verified checkpoint: maps/round01-interim.json, generated/round01-interim, analysis/round01-interim-verification.json. ROM classification: 51.31% (134524 / 262160 bytes classified; 127636 bytes unknown). 1501 observed ROM instruction starts, header, vectors and complete CHR pattern storage annotated; no ROM upload origin asserted.

Round01 frontier update: natural street gameplay plus artificial town/countryside/road visits confirmed by distinct ready/action frames. Cursor $0770 order is street,town,countryside,road,hotel (external walkthrough order differs). Scene IDs observed: town13, countryside24, road12. Artificial menu patches and snapshots are logged in area2/3/4-route.json; initial hotel selection remained at menu because forced cursor4 animation had not settled when Start was pressed; one corrected settled-cursor attempt is active. Live bridge was SIGTERM'ed by execution environment after a long lifetime; snapshots survived. Saved natural classification evidence remains valid; later execution is being recaptured from snapshots before annotation. No lost trace is used as observation evidence.

Saved current map: 154891 /262160 bytes classified (59.08%), 107269 unknown; 241 regions. This includes 1642 replay-observed ROM starts in addition to prior natural evidence, seven exact 152-byte bootstrap copies with static context and no reachability claim, seven duplicate vector records, repeated non-code scene data $180A8-$1BC1F, and bounded uniform data runs. Inspection artifacts and rationale retained in round01/. Final validation/checkpoint pending after active stage attempt. Toolkit report now has one documented-limit missing-feature item (NES-001), no blocker or toolkit changes.

## Round01 disassembly completed — incomplete ROM

ROM classification: 60.75% (159272 / 262160 bytes classified; 102888 bytes unknown).

Classified kinds: 11476 code, 16724 data, 131072 image bytes. All492 structural annotations have nonempty evidence; code views are bank-qualified. Generic data lacks semantic labels where unresolved. Unknown gaps are excluded; there are267 exact gaps (round01/unknown-final.json).

| PRG8K bank | Code | Data | Unknown |
|---:|---:|---:|---:|
|0|680|0|7512|
|1|214|6|7972|
|2|310|0|7882|
|3|241|6|7945|
|4|164|119|7909|
|5|2530|6|5656|
|6|480|0|7712|
|7|0|617|7575|
|8|415|464|7313|
|9|36|6|8150|
|10|708|222|7262|
|11|0|6|8186|
|12|152|8040|0|
|13|0|7190|1002|
|14|3506|20|4666|
|15|2040|6|6146|

Header:16 data/0 unknown. CHR physical4KiB banks0–31: each4096 image/0 code/0 unknown (counts-final.json lists each). CHR storage identification is structural, independent of how many banks were seen at runtime.

Execution evidence:4666 unique accepted physical ROM instruction starts across retained natural and artificial contexts (contexts-final-union.json); this is separate from11476 classified code bytes and whole-ROM percentage. No RAM upload-origin claim. Zero-capacity traces intentionally drop detail; final hotel and room23 summaries have aggregate_dropped=0, with no unreported budget stop. Initial180-frame timeout is recorded separately and not reused as lost execution evidence.

Progression: natural title/menu and street; artificial town13/countryside24/road12/hotel18 confirmed with different frames, HUD/ammo and movement/jump/action. Hotel retry succeeded after menu animation settled. Supported pending-room23 test initialized a cavern, falsifying the contiguous-hotel-room/roof guess; it did not reach ending. Boss encounters and ending remain deferred: room/object trigger contracts require redirect investigation (R01-L06); do not brute-force arbitrary RAM or repeat long play. The independently supported bank10 ending renderer and154-byte command stream are classified Static, without an ending-visit claim.

Verified final checkpoint: maps/round01-disassembly.json; generated/round01-disassembly/game.asm; analysis/round01-disassembly-verification.json. map.validate passed; generated source rebuilt byte-identically with SHA25657dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0; input unchanged. Current-source commentary/readability has not run; structural annotation coverage is not editorial coverage.

Toolkit findings:0 confirmed bugs,0 suspected bugs,1 missing feature NES-001; no blocker. See toolkit-issues.md. Toolkit untouched. Disk remains bounded; analysis evidence includes selected snapshots/captures only. One pass completed; next phase is commentary, then redirect. This is an ordinary productive easy-gain handoff, not a terminal exhaustion claim.

## Round01 commentary completed — current source readable, ROM incomplete

All currently classified source reviewed and annotated in commentary/source, with shared hardware/storage symbols and bank-distinct routine/branch labels. Review scaffold preserved:759 entries (492 classified,267 explained unknown gaps),98 distinct meaningful units with bank contexts. No current-source readability range deferred. Unknown bytes remain unknown; semantic and reachability limitations are local in source and commentary/uncertainties.md. Final editorial audit remains pending.

Fresh commentary/verification.json passed byte-identically with unchanged ROM SHA25657dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0; reading-after.asm refreshed. Map identity bc031564f0c7f72a9ab1c919adc02b5535fd4e04125b3b44bb5bf469e9caf569 matches frozen/current/disassembly maps. Classification unchanged at60.75%,159272 classified/102888 unknown bytes. Full details and next inputs: round01-commentary-handoff.md. Proceed to redirect, retaining R01-L06/L07/L08 and historical negative-result scope. Toolkit report unchanged:0 confirmed bugs,0 suspected bugs,1 missing feature NES-001; no blocker or toolkit edits. No archive/publication/cleanup.

## Round01 redirect — active round01-contracts-20261127
Current-source commentary gate complete. Frozen checkpoint bc031564f0c7f72a9ab1c919adc02b5535fd4e04125b3b44bb5bf469e9caf569,159272 classified/102888 unknown. Research-only phase; plan/frontier in analysis/redirect/round01-contracts-20261127/plan.md. R01-L06 pending scene/ending contract and R01-L08 direct callees/data patterns under investigation; no terminal exhaustion claim.

Redirect round01-contracts-20261127 interim: artificial ending text confirmed from hotel snapshot (0760=6,0768=0,40frames), renderer99F1 fetched in[10,11,14,15]; source scene18 pointer/caller resolved. Combined fixed scene graph currently6832 candidate code bytes; banked/direct/return-contract graph3478; independent generic data pattern proposals35229. All remain proposals, accepted classification unchanged159272/102888. Durable methods/results/frontier: analysis/redirect/round01-contracts-20261127/result.md. Audio indirect dispatch and representative boss/state shortcut remain active research; no terminal exhaustion claim.

Redirect expanded closure: all106 distinct object handlers from110-entry830D dispatch followed, audio command dispatch and mode/NMI/HUD initializer tables followed. Banked proposal graph18015 bytes, fixed7440, no unresolved call frontier in banked closure. Player animation/metasprite and palette consumer data additionally resolved; exact proposal/overlap audit pending. Corrected FAFD physical-header offset premise in result.md, reopened only matched restoring-bank continuation. Scene12 artificial street visit confirmed, no boss identity claim.

## Round01 redirect handoff saved
Combined proposal audited:25455 code +76446 data =101901 proposed bytes, zero accepted additions; frozen map159272/102888 unchanged. Exact267-gap partition, per-bank proposal counts and34 residual intervals/987 provisional bytes are in analysis/redirect/round01-contracts-20261127/unknown-ledger.json and reconciliation.json. Updated R01-L06/L07/L08 histories, no added IDs. Pending50 supported transition confirmed interlevel portrait/dialog, not final scene initializer; terminal congrats text separately visited artificially. Durable handoff analysis/round01-redirect-handoff.md. No terminal exhaustion claim; strongest residual structural-contract frontier retained in result/residual review. Existing byte-identical commentary/source/map/ROM/configured binary identities preserved.0 new toolkit findings; existing NES-001 remains nonblocking. No publication/archive/cleanup/map edits.

## Round01 redirect continuation requested by coordinator
Combined handoff inspected; phase not advanced. Its AAFB mixed277-byte APU/frequency-table endpoint method remains concrete and promising. Same redirect worker resumed with this question and additive durable continuation requirement; preserve completed attempt101901-byte proposal and frozen map. No terminal exhaustion accepted, no empty workflow cycle.

## Same round01 redirect continuation — AAFB contract review
Coordinator identified unfinished actionable local method in prior nonterminal handoff. New unique continuation analysis/redirect/round01-aafb-continuation-20261127 preserves previous attempt immutable. Frozen map/state unchanged; original101901 proposals preserved. AAFB prefix uses established A3B2 frequency table/APU channel writes and0608 cursor; following bytes become constrained-bit texture without a valid return contract. Exact prefix/suffix boundary and connected residual typed mechanical contracts under review; actual caller is not imposed as prerequisite.

## Round01 redirect continuation reconciled handoff
AAFB exact19-byte frozen-observed clone and255-byte textured suffix independently supported;BD08AA transition retained3unknown. Connected audio interface/status/stop and independent typed mechanics reviewed without missing-caller prerequisite. Added517 code/437 data=954 proposed bytes; combined25972 code/76883 data=102855,33 provisional residual bytes/14 intervals. Zero overlaps/outside-complement; accepted classification unchanged159272/102888. New exact ledger/reconciliation and complete local residual reasons in analysis/redirect/round01-aafb-continuation-20261127. Previous attempt/handoff immutable. Current additive handoff analysis/round01-redirect-continuation-handoff.md;R01-L08 history appended. No identified promising actionable reviewed continuation remains; no terminal exhaustion/completion claim. All frozen identities preserved; no new toolkit issue.

## Round02 disassembly independent review active
Frozen159272/102888 retained. Frontier analysis/round02/plan.md; combined102855-byte proposal awaits independent primary-evidence/bank/boundary audit. Commentary unchanged.

## Round02 disassembly completed — incomplete ROM

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

Accepted102855 additional bytes:25978Code/76877Data. Total37454Code/93601Data/131072Image. Independent review corrected physical46C2..46C8 from proposed genericData to Static object-kind clear helper using0320/X-slot ABI, allocator/zero-empty consumer and exactRTS/neighbor boundary; preceding53 mask/ramp bytes remainData. Primary review: round02/review.md, object-clear-contract.md, primary-audit.json. All492 previous regions exactly preserved;310newCode+117newData regions=919total. All classified regions have evidence; all new code views bank-qualified. Static code is not runtime coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6192|1982|18|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Full exact counts and14-gap33-byte complement: round02/counts-final.json and unknown-final.json. Residuals:6 isolatedRTS bytes,8 isolatedJMP instructions,3-byte AAFB transition; code/data interpretation remains materially ambiguous, not merely unexecuted.

Execution evidence reused208 newly accepted physical instruction starts/457bytes from saved artificial ending/interlevel/scene contexts, independently matched by physical/CPU/bank and positive hits; no unchanged experiments repeated. Prior4666 unique physical starts plus208=4874 supported physical starts across retained natural/artificial records. No new gameplay visit/boss/natural ending claim. Saved representative five areas, cavern shortcut, interlevel dialog and congrats overlay remain valid; proper ending initialization/natural progression unresolved.

Fresh checkpoint maps/round02-disassembly.json; generated/round02-disassembly/game.asm; analysis/round02-disassembly-verification.json. map.validate passed and generated rebuild byte-identical SHA57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0; mapSHA40f409c4d6ffbb214e65b030702e048faf9ee369decfc79a1caeddf997063d85. maps/current.json and analysis/state.json match. Original commentary/source/game.asm,symbols.inc and verification hashes preserved (round02/final-identities.json). Current-source commentary was complete for prior checkpoint; new102855bytes await full current-source review, so readability is not asserted for expanded source.

Lead R01-L08 verified supported batch with correction/history; R01-L06 retains natural ending/boss uncertainty; R01-L07 existing renderer retained. One substantive pass complete; next full current-source commentary then redirect residual/rejection review. No terminal exhaustion claim. Toolkit0confirmed bugs/0suspected bugs/1missing feature NES-001, nonblocking, no new issue; see toolkit-issues.md. No ROM/toolkit/commentary edits, cleanup, archive or publication.

## Round02 commentary completed — current-source readability

All933scaffold entries/870units reviewed across37454Code/93601Data/131072Image and33explainedUnknown; no unreviewed classified gaps. Entire old commentary preserved at round-2/commentary-round01-preserved,27file hashes unchanged.492exact physical/kind/phase1-equal classified blocks retained and dependencies rechecked; new427regions and14unknown intervals explained. Added kind-entry contracts, shared RAM/object/action fields, bank-qualified tables and control labels; corrected stale gap claims and4CPU-alias references. Scope/location/count checks round-2/readability-scope.json; complete frontier round-2/frontier.json. Fresh commentary/verification.json byte-identical ROMSHA57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0; sourceASM24c7de40bfd257873356773a22e40e99dae2a2151d10bc570b468d05c72734ba, symbolsfc6943778fb22a306018e6209ec5c2d338c4df7fd82e131d0bead2a75a1f92a7; reading-after refreshed. Map/state40f409c4d6ffbb214e65b030702e048faf9ee369decfc79a1caeddf997063d85 unchanged. Classification incomplete99.99%/33unknown; final editorial audit pending, not run. Handoff round02-commentary-handoff.md supplies residual constraints/rejection-review and natural ending uncertainty for redirect. Toolkit0confirmed/0suspected/1nonblocking missing featureNES-001, no new issue. No ROM/toolkit/classification/cleanup/archive/publication changes.

## Round02 redirect — contract review active
Attempt analysis/redirect/round02-contract-review-20261127; frozen map/state40f409c4d6ffbb214e65b030702e048faf9ee369decfc79a1caeddf997063d85. Current source fully readable; research only. Source-driven world1898 trigger constructs kind6A boss with actual accepted handler fetches. Supported defeat counter/reaction shortcut yields kind6C and scene counter1 but script waits on active JumpPhase. Independent pending scene1C initializes kind68 cave boss plus59 projectiles, movement/action exercised; actual frame and contexts preserved. Reviewing interleaved4-veneer cluster1EBCB..1EBD7 as corrected6-byte proposal; original no-incoming-edge result remains sound but does not alone settle bounded cluster role. No map/source/toolkit edits. Current frontier in attempt/frontier.md; ongoing, no terminal assessment.

Round02 redirect handoff: R02-L01 ready6StaticCode bytes,0accepted; acceptedunknown33/14 unchanged,provisional27/12. New boss/progression results and corrected failed-gate route retained. Complete combined proposal/rejection review in analysis/redirect/round02-contract-review-20261127; independent disassembly next. Frozen source/map/ROM hashes unchanged, existingbyte-identicalcommentary preserved; no newtoolkitissues. No currently promising supported continuation remains; this is productive proposal handoff,not terminalROMcompletion.


## Round03 disassembly — incomplete

ROM classification: 99.99% (262133 / 262160 bytes classified; 27 bytes unknown).

Exact percentage 99.98970094598718%. Accepted6StaticCode bytes R02-L01 after independent anchored four-veneer review (round03/review.md; primary-decode.json). Prior919regions preserved exactly;921total. Total37460Code/93601Data/131072Image. All classified regions have evidence; new code views [unknown,unknown,14,15]. No observed/natural entry claim. Execution coverage unchanged by these Static annotations; prior4874 supported physical instruction starts plus redirect artificial boss evidence remain separate from structural coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6198|1982|12|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Exact counts/complement round03/counts-final.json and unknown-final.json:27unknown/12intervals. Remaining isolated returns/transfers and AAFB transition retain scoped uncertainty in redirect/round02-contract-review-20261127/rejection-review.md; no unchanged failed experiments replayed. Completed boss/progression evidence reused; proper ending remains unproved.

map.validate passed; fresh maps/round03-disassembly.json and generated/round03-disassembly verified byte-identical by round03-disassembly-verification.json. Map/state SHA f58e771c9394b3637817b88866b524a97a54e20b840b01e59eea09a0219019a4. ROM SHA unchanged57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0. All commentary files hash-preserved (round03/final-identities.json);933entry/870unit prior readability retained but new6bytes require commentary update. Final editorial audit pending. Toolkit0confirmed/0suspected/1existing nonblocking missing featureNES-001 (toolkit-issues.md), no new issue. No ROM/toolkit/commentary edits, archive,cleanup or publication. Handoff round03-disassembly-handoff.md; next full current-source commentary.

## Round03 commentary completed; redirect active
Current-source readability933entries/872units complete; no pending classified ranges. Full prior commentary preserved under round-3/commentary-round02-preserved;931unchanged inventory intervals carried with exact identity/dependency checks, twoStatic veneers added at1EBCB/1EBD1. Fresh commentary/verification.json byte-identical, reading-after refreshed, current source ASM496a7c3a66e197d198131460d4a611d6af887985be71bad0c2b4dd649bc16193/symbolsfc6943778fb22a306018e6209ec5c2d338c4df7fd82e131d0bead2a75a1f92a7. Input/output checkpointf58e771c9394b3637817b88866b524a97a54e20b840b01e59eea09a0219019a4 unchanged;R02-L01 consumed in commentary, no new lead produced. Handoff round03-commentary-handoff.md. Separate round03_redirect worker active reviewing27unknown/12intervals and prior scoped rejections/progression evidence; no terminal assessment accepted. Final editorial audit pending.

## Round03 redirect residual review — 2026-11-27
Current-source commentary gate complete (933 entries/872 units, byte-identical); redirect starts from f58e771c9394b3637817b88866b524a97a54e20b840b01e59eea09a0219019a4 with 27 unknown bytes/12 intervals. Unique research: analysis/redirect/round03-residual-review-20261127/. Rechecking scoped primary evidence and current neighbors; no unchanged route replay. Found stale R01-L06 ready status inconsistent with its exhausted recorded frontier; registry reconciliation pending. ROM/map/state/source/toolkit immutable.

Round03 redirect completed as terminal incomplete recommendation pending independent coordinator inspection. Map-derived exact complement confirmed 27 bytes/12 intervals; no proposals or actionable new methods. Current source neighborhoods, primary clone/typed-contract/decode/direct-edge/pointer evidence and accepted interleaved transfer review assessed in analysis/redirect/round03-residual-review-20261127/rejection-review.md. R01-L06 stale ready status corrected with attempt history retained. No ready leads remain. ROM/map/state/source/toolkit unchanged; readability 933 entries/872 units complete and fresh byte-identical commentary verification retained. Final editorial gate pending. Zero confirmed/zero suspected/one existing nonblocking missing feature NES-001; no new toolkit issue. Handoff analysis/round03-redirect-handoff.md.

## Round03 terminal recommendation returned for corrected primary premise
Coordinator inspected primary current source and rejected phase termination pending correction at physical1EA26: two preceding consecutive establishedJMPs, not one, form3transfer local cluster with candidate. Same redirect worker resumes additive continuation and consistent smaller-cluster comparison; prior recommendation preserved. No classification/source edits or empty workflow cycle;27unknown unchanged.

## Round03 redirect same-phase correction — 2026-11-27
Coordinator rejected stopping premise: prior review omitted established JMP125472 immediately before Observed125475 and candidate125478. Additive investigation analysis/redirect/round03-transfer-continuation-20261127/ preserves prior records. Three-transfer cluster plus branch-entered second anchor and typed continuations supports R03-L01 exact3byte Static proposal at125478; no entry/interleaving prerequisite. Related125017 pair reevaluated under same independent-anchor criterion and remains ambiguous. No runtime/map/source edits. Prior terminal recommendation superseded; current handoff is productive proposal for independent disassembly, accepted counts unchanged262133/262160 with27unknown/12intervals.


## Round03 disassembly — incomplete

ROM classification: 99.99% (262136 / 262160 bytes classified; 24 bytes unknown).

Exact percentage 99.99084528532194%. Accepted3StaticCode bytes R03-L01 after independent anchored three-transfer review (round04/review.md; primary-decode.json). Prior921regions preserved exactly;922total. Total37463Code/93601Data/131072Image. All classified regions have evidence; new code views [unknown,unknown,14,15]. No observed/natural entry claim. Execution coverage unchanged by these Static annotations; prior4874 supported physical instruction starts plus redirect artificial boss evidence remain separate from structural coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6201|1982|9|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Exact counts/complement round04/counts-final.json and unknown-final.json:24unknown/11intervals. Remaining isolated returns/transfers and AAFB transition retain scoped uncertainty in redirect/round02-contract-review-20261127/rejection-review.md; no unchanged failed experiments replayed. Completed boss/progression evidence reused; proper ending remains unproved.

map.validate passed; fresh maps/round04-disassembly.json and generated/round04-disassembly verified byte-identical by round04-disassembly-verification.json. Map/state SHA 7cb50775f9bd458e95d9471e3b99a5bef7392e749ee29fc18272d5e18918bd6b. ROM SHA unchanged57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0. All commentary files hash-preserved (round04/final-identities.json);933entry/872unit prior readability retained but new3bytes require commentary update. Final editorial audit pending. Toolkit0confirmed/0suspected/1existing nonblocking missing featureNES-001 (toolkit-issues.md), no new issue. No ROM/toolkit/commentary edits, archive,cleanup or publication. Handoff round04-disassembly-handoff.md; next full current-source commentary.

## Round04 commentary handoff

Full current-source readability complete: 933 reviewed entries/873 units, no pending classified gaps; 24 unknown bytes in 11 intervals remain honest. Previous 27 commentary files hash-preserved under round-4/commentary-round03-preserved; 932 exact range/metadata records carried. Only EA16->ECBC veneer changed source. Fresh byte-identical verification passed and reading copy refreshed; final audit pending. Map/state 7cb50775f9bd458e95d9471e3b99a5bef7392e749ee29fc18272d5e18918bd6b unchanged. See round04-commentary-handoff.md and round-4/readability-scope.json. No new toolkit issues; existing NES-001 nonblocking.

## Round04 redirect residual review — 2026-11-27
Current933entry/873unit readability and byte-identical gate complete. Exact current map complement24bytes/11intervals confirmed; unique research analysis/redirect/round04-residual-review-20261127/ refreshes ledger/neighbors/identities and compact primary-evidence rejection review. Corrected EA10/EA13/EA16 inference retained; E849/E84C distinction depends on independent separate-entry organization, not caller/count/interleaving requirements. Other return/transfer/clone competitors and progression initializer obstacle retain sound scoped review. No new proposal, changed actionable method or ready lead; no productive frontier interrupted. Terminal incomplete recommendation pending independent coordinator inspection. leads.json adds empty pass without changing historical outcomes. ROM/map/state/source/toolkit unchanged; no runtime replay, cleanup/archive/publication or editorial audit. Zero confirmed/zero suspected/one existing nonblocking missing featureNES-001, no new toolkit issue. Handoff analysis/round04-redirect-handoff.md.

## Coordinator accepts terminal-incomplete investigation; final acceptance active
Round04 redirect reasoning/decisive primary evidence inspected under evidence-policy. No remaining actionable corrected method/lead or interrupted frontier;24unknown11intervals remain genuine structuralambiguity. Terminal investigation status acceptedINCOMPLETE, not blocked and not wholeROMcomplete. Final editorial acceptance delegated back to current commentary worker with sound prior933entry/873unit credit; toolkitcommentary audit/store/map/byteidentity checks and finaldocument accounting still pending. Noarchive/cleanup/publish authorized or run.

## Terminal handoff — coordinator workflow complete, ROM incomplete
ROM classification: 99.99% (262136 / 262160 bytes classified; 24 bytes unknown). Whole-ROM classification remains INCOMPLETE:11exact intervals, no speculative fills. Final checkpoint maps/round04-disassembly.json/state/current SHA7cb50775f9bd458e95d9471e3b99a5bef7392e749ee29fc18272d5e18918bd6b unchanged; final source byte-identical with editorial audit933entries/873units complete and readingcopy refreshed. Current source SHA10467c25f5aab21a295288bb6ea590785bb1b2dd44ca87730a55088736890313. Configured store/mapvalidation and independent coordinatorchecks passed. No ready leads, interrupted productive work or blocker; accepted terminal-incomplete reasoning links in terminal-handoff.md/coordinator-audit.md. R03-L01 consumed/verified, round04redirect produced no newlead. Scenario aggregate stale statuses reconciled with history preserved, not new runtime. Final artifact/document accounting: archive-options.json and archive-document-selection.json, all final results preserved; no archive/cleanup/publish/toolkit/ROM changes. This concludes orchestration only, not ROM classification. Reopen on a concrete corrected inference or supported new discriminating method, not unchanged automatic replanning.
