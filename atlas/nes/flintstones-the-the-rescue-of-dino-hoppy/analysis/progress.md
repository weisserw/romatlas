# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly in progress

Baseline established once: `analysis/baseline-verification.json`, byte-identical rebuild from `maps/baseline.json` into `generated/baseline`. Input identity unchanged.
Live RPC host: `analysis/r001/rpc_host.py`, exec session 66463. File request/response transport in `analysis/r001/q*.json` and `r*.json`, durable RPC ledger `analysis/r001/rpc.jsonl`; use `analysis/r001/rpc.py` helper sequentially. Socket transport was unavailable under sandbox; file transport works. No toolkit modifications.
Startup advanced 90 frames before bounded 30000 ms timeout; 1576 distinct fetched addresses including RAM trampoline $01fd. Current title identifies The Flintstones: The Rescue of Dino & Hoppy (1991 Taito). Context [6,7,14,15]. Reset $f752 physical 128866 validated against header/vector and decoded initialization; initial static traversal stops at mapper register write as documented.
Next: inspect/persist observed-context candidates, classify header/CHR with format evidence; bounded title/gameplay progression. No classification annotations committed yet. Pass not complete.

### Batch 1 preserved classification

`maps/r001-batch2.json`, `generated/r001-batch2`, `analysis/r001-batch2-verification.json` verify byte-identical. 3322 observed PRG code bytes (1575 unique ROM instruction starts, 84 contiguous context-compatible regions); 16-byte header, 6 vector bytes and 262144-byte CHR Image extent classified Static. Total 265488 / 393232 classified (67.51%), 127744 unknown. No data-by-nonexecution inference. An earlier `r001-batch1` checkpoint contains an empty pre-annotation map after a rejected missing-id edit; retained as history, superseded by batch2.

File-RPC host session ended (exit 143) before later title-transition contexts were saved; startup contexts preserved. Switched to direct child JSON-RPC driver `analysis/r001/direct.py` for bounded self-contained batches and durable snapshots, avoiding dependence on long host lifetime. All records retained. Initial map.annotate missing/id semantics errors corrected using documented example id=0; no toolkit issue inferred.

### Batches 2–3

`r001-batch3` verifies 3133 additional generic-data bytes: maximal uniform PRG runs >=24 bytes, exact boundaries and neighboring table/pattern transitions inspected; compared saved fetch/code evidence. Specific consumer/layout/fill purpose unresolved. `analysis/r001/uniform-runs.json` and `rpc-direct.jsonl` retain annotation evidence. Not inferred merely from absence of execution.

`r001-batch4` verifies 2002 additional observed code bytes (88 regions), exact starts/contexts `analysis/r001/contexts-game1.json`, accepted natural title Start after prompt, intro at frame262 shown in `game1.png`. Durable snapshot `game1.snapshot.json`. Total classified 270623 / 393232 = 68.82%, 122609 unknown; code 5324. Full unique startup+intro execution coverage separate from classification; RAM trampoline excluded from ROM code count.

Current bounded batch `gameplay2.py` (exec session 90133): restore game1, explicit Start press/release then 180 frames with trace disabled to advance dialogue, export scene/snapshot. No repeated failed route; this tests intro skip rather than title Start. Static connected candidate inspection still pending; later-game state contract remains unknown and should become a concrete redirect lead if not readily recovered.

### Static and gameplay batches 4–5

`r001-batch5` verifies +277 Static code bytes: inspected coherent unexecuted alternate paths connected to accepted fetch roots (audio channel control, mode dispatcher, NMI, decompressor, OAM clipping); `r001/static-extra-inspected.json`. Startup prototype used shared `budget`, but NES implementation uses `max_instructions`; no false budget/exhaustion claim retained.

`r001-batch6` verifies +3572 observed code bytes from natural stage0 movement/jump/club input (right+a+b30, release10, Start2/release2) after `game2.snapshot.json`. `mechanics.png` confirms Fred moved; this short Start did not display pause. `contexts-mechanics.json` and durable snapshot. Total 274472 / 393232 = 69.80%, 118760 unknown; code9173, data3155, image262144.

`gameplay2` completed: intro skipped with Start2/release180; stage0 rendered. New bounded shortcut experiment uses fresh game2 snapshot, $0303=$0a and $0300=$08 to select stage and normal death/restart transition. $0303 consumer comparisons and $0300 bit $08 death handler checked (`stage-decode.json`, `shortcut-contract-inspection.json`). Artificial reachability will remain separate. Live direct script `shortcut.py` session recorded by tool; saves per30-frame output and contexts. Later milestones still under practical best-effort exploration, not declared exhausted.

### Shortcut and connected static batch, in progress

Shortcut session53636 completed naturally: patches $0303=$0a, $0300=$08; 90 traced frames produced a normal life decrement and black stage transition, not yet a verified later-area visit. `shortcut10.snapshot.json`, three scene frames, `contexts-shortcut10.json`. Settling continuation session99660 completed: 120 untraced frames after snapshot then20 traced right+a+b frames, stage remains $0a with mode5 and clear status; `shortcut10-settled.snapshot.json`, `shortcut10-settled.ppm`, `shortcut10-exercised.ppm`, `contexts-shortcut10-settled.json`. Scene inspection next; do not infer successful visit from RAM alone.

Connected static discovery with correct NES `max_instructions=15000` from current classified entry views completed: 3852 instruction hypotheses,1364 new starts/3096 bytes; no budget exhaustion; one unresolved indirect target at physical79966. All new instruction text reviewed (`static-full-inspected.txt`), coherent alternatives in physics/collision/damage/object state/PPU interpreter/audio/OAM. No illegal opcode/data-like decoding appeared. Session71048 is annotating these static exact extents, then observed shortcut roots and checkpoint r001-batch7. This is finite supported easy-gain work, not open-ended research. Remaining: inspect later scene, practical ending shortcut attempt if same recipe works, final counts/evidence/scenarios and handoff. Missing stage-loader/terminal contracts will go to redirect.

### Batches 6–7 and pass frontier

`r001-batch7` verified +3096 connected Static code and +382 artificial death/reload observed code. `r001-batch8` verified +1151 observed code from successful stage$0a cliff-area movement. Total279101/393232=70.98%,114131 unknown. Blue-rock cliff/flying enemies scene `shortcut10-settled.png` confirms later visit; artificial only. Initial patched stage rendered transient corrupt tiles while reloading, then coherent area after full210frames.

Practical final-stage attempt session81131 completed: fresh clean game2 snapshot, stage$11 (17) plus death bit$08,210untraced settling frames then20traced right+a+b. Engine reverted $0303 to0; terminal/final visit not demonstrated. Scene and snapshot retained (`shortcut17-settled.*`, `shortcut17-exercised.ppm`, `contexts-shortcut17.json`). Likely dependent progression/selector contract missing; no further arbitrary patching in this pass. Ending remains attempted/deferred for redirect. Toolkit report now has one suspected issue NES-001 concerning false discovery execution-coverage fields; workaround exact accepted-root joins. No blockers.

## Round 1 disassembly pass completed — incomplete ROM

ROM classification: 70.98% (279101 / 393232 bytes classified; 114131 bytes unknown).

Final checkpoint `maps/r001-disassembly.json`, `generated/r001-disassembly`, `analysis/r001-disassembly-verification.json`: map validated, whole-image rebuilt byte-identically; map SHA256 e469ba65ce42e59654ef450c3bdd1d4fae89f860b7ab1dcb0cfc2fb52439dafd. Input SHA256 unchanged. Internal state `analysis/state.json`, portable map `maps/current.json`.

Code 13802; Data3155 (header16, vectors6, generic uniform3133); Image262144. Evidence annotations 1954/1954 regions, code views retained; semantic labels 3 only. Commentary/readability not complete. Observed execution union 5056 unique ROM starts, 9739 context identities, RAM starts [509]; distinct from classified byte counts. Detail buffer capacity0 drops intentional; saved summary aggregate_dropped0. No unbounded captures.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG-00 | 0 | 50 | 8142 |
| PRG-01 | 0 | 252 | 7940 |
| PRG-02 | 0 | 133 | 8059 |
| PRG-03 | 0 | 133 | 8059 |
| PRG-04 | 0 | 93 | 8099 |
| PRG-05 | 0 | 438 | 7754 |
| PRG-06 | 1720 | 0 | 6472 |
| PRG-07 | 0 | 76 | 8116 |
| PRG-08 | 775 | 229 | 7188 |
| PRG-09 | 141 | 168 | 7883 |
| PRG-10 | 4689 | 34 | 3469 |
| PRG-11 | 138 | 252 | 7802 |
| PRG-12 | 179 | 0 | 8013 |
| PRG-13 | 0 | 421 | 7771 |
| PRG-14 | 3062 | 527 | 4603 |
| PRG-15 | 3098 | 333 | 4761 |
| CHR00–31, each | 0 | 8192 | 0 |

Full counts and exact unknown complement: `analysis/r001/classification-summary.json`, `analysis/r001/per-bank-counts.csv`. CHR physical identity is separate from PRG8KiB indices.

One suspected toolkit bug NES-001; zero confirmed bugs/missing features, no blockers. See `analysis/toolkit-issues.md`. No toolkit changes. Next phase commentary across the full current classified source, then redirect for dispatcher/data banks/progression contracts. This pass stops after finite connected discovery, representative initial/later mechanics, and unsuccessful final-state shortcut yielding no additional code. It does not declare investigation terminally exhausted; unresolved actionable research is preserved in leads and handoff.

## Round 1 commentary in progress

Prepared absent commentary with supported `scripts/commentary.py prepare .`: frozen map/state SHA256 e469ba65ce42e59654ef450c3bdd1d4fae89f860b7ab1dcb0cfc2fb52439dafd, byte-identical baseline, 2205 full-image scaffold intervals. Full 13802-byte classified code inventory inspected as instructions (`analysis/r001/commentary-compact.txt`); classified data/header/vector/CHR and all unknown boundaries remain in scope. Draft mechanical unit descriptions persisted in `analysis/r001/commentary/edit.py`, covering all classified code banks 6,8,9,10,11,12,14,15. Source edits and semantic review still pending; phase not ready for redirect. Next apply consistent symbol and unit explanation transform to the independent source, inspect results and correct mechanical interpretations, verify, refresh reading copy and complete review metadata. All 114131 unknown bytes retain classification unchanged. No live emulator or RPC handle; local bounded file work only.

Commentary full-source mutation now applied. First coherent verify passed byte-identical with 213 mechanical unit descriptions, 829 control labels, shared operand symbols and all data/CHR/unknown-span notes. Remaining phase work is alias/branch editorial correction, full review records, fresh final verification and reading-copy refresh. No runtime session; no structural edits.

Commentary correction batch retains byte identity: all 829 control labels now describe routine/storage/control roles; 76 table-consumer aliases explicitly do not classify backing bytes or prove extents. All 24 unresolved raw direct-control targets have nearby uncertainty notes. Corrected PPUSCROLL axis names and shared scratch overlays. Remaining phase work: review metadata and explicit questions, final verify/read, compact handoff. No structural map modifications.

## Round 1 commentary completed — current source readable, ROM incomplete

Readability covers all13802 code bytes,3155 classified data bytes and262144 CHR bytes, with251 explained unknown spans. Preserved2205-entry scaffold reviewed;213 unique mechanical units and829 control labels;76 table-consumer aliases and24 explicit unresolved direct-control sites. Full scope and source hashes: `analysis/r001-commentary-scope.json`. Current source `commentary/source/game.asm`, shared symbols `commentary/source/symbols.inc`, refreshed `commentary/reading-after.asm`; exact byte-identical final verify `analysis/r001-commentary-verification.json`. Original ROM, maps/current.json and analysis/state.json unchanged. No current-classified-source readability gaps deferred.

Source covers audio, mode/title/intro, scripts, player/action/enemy fragments, collision/camera/map-strip rendering, palette/PPU/NMI/IRQ and mapper/task scheduling. Unknown mechanics/meanings are explicit locally and in `commentary/uncertainties.md`. Leads refined with script command/carry mechanics, checkpoint overwrite and signed4.4 axis/layout contracts. Classification remains279101/393232=70.98%,114131 unknown. Final editorial/archive acceptance remains pending separately; no audit/archive/publish. Toolkit report unchanged (1 suspected bug,0 confirmed,0 missing,no blockers); no new commentary issues or toolkit edits. Compact handoff `analysis/handoff-r001-commentary.md`; redirect should continue the existing actionable leads.

## Round 1 redirect active — r001-20261211-a

Input maps/r001-disassembly.json and completed commentary handoff/verification, frozen counts279101 classified,114131 unknown. Research only; map/state/source remain unchanged. Attempt `analysis/redirect/r001-20261211-a/plan.md`. Finite command-domain correction:32 possible arithmetic indices do not establish32 entries; first26 pointers end exactly at independently coherent handler$b885, while six higher indices reinterpret code bytes. Connected handler decode and bounded static discovery persisted in attempt decode/graph evidence; reviewing branches/helpers/callbacks. Checkpoint overwrite contract now supports transition bit$40 plus explicit$05e5 instead of failed stage-only death patch; bounded representative later/special-stage runtime batch in progress. Next close script helper boundaries, evaluate stage output, then inspect independent patterned-bank consumers and unresolved controls before combined handoff. Disk27G free; scratch empty. No classification proposals accepted yet.

Redirect progression milestone: source-supported0303+05e5+08 restart succeeded for stages$11,$12,$13 (boss machine, basketball dialogue/court, industrial combat). Saved initialized snapshots, frames and20frame actual execution roots. Transition40 from initialized stage11 selected screen mode6;480+900frames showed Dino and ending narrative ('brought Dino and Hoppy back...'), confirming artificial ending sequence visit. Exact research evidence `analysis/redirect/r001-20261211-a/results.md`; maps/source unchanged. Reviewing candidate code/data and extending basketball past dialogue before combined handoff.

## Round 1 redirect complete — ready combined review batch

`analysis/handoff-r001-redirect.md` and version1 `analysis/leads.json` package updatedL01/L02/L03 plus newL04. Proposed57329unique unknownbytes,accepted0; frozen114131unknown unchanged. All supplied script/state/table, stage/checkpoint/ending, larger data-bank and24raw-control avenues investigated; coherent callbacks/helpers/initializers followed and combined. Artificial bossmachine,basketball activeplay,industrial combat,endingnarrative/staffcredits visited.1906manual instructions audited and actual contextualroots saved; generic resourceData supported by non-instruction patterns+consumer/boundary inspection. No live server/emulator. ROM/map/state/source hashes unchanged; no toolkit/archive/publish. Next independent disassembly review; no terminal exhaustion or final acceptance.

## Round 2 disassembly active

Input verified maps/r001-disassembly.json; restore analysis/state.json. Independent primary consumer/control, exact code/data barriers and physical-bank context review of combined R001-L01..04 underway. No replay of unchanged saved gameplay. Review frontier: patterned resource banks0..5, exact manual spans and artificial accepted-fetch roots. Baseline279101 classified/114131 unknown; proposals not yet accepted. Existing commentary preserved for separate next phase.

## Round2 disassembly completed — incomplete ROM

ROM classification: 85.56% (336446 / 393232 bytes classified; 56786 bytes unknown).

Accepted57345new bytes including16byte equipment continuation. Independent evidence/provenance review `analysis/r002/review.md`; bounded RPC/decode/accepted-root identity ledger `analysis/r002/rpc.jsonl`. Saved map/state and fresh byte-identical checkpoint `maps/r002-disassembly.json`, `generated/r002-disassembly`, `analysis/r002-disassembly-verification.json`. Code20516; other classified315930; evidence regions3530/3530. Observed execution union6694physical starts/12364context identities, separate metric; artificial fetch provenance retained. Existing commentary unchanged and now needs full changed-source review. Exact unknown complement/per-bank ledger `analysis/r002/classification-summary.json`, `unknown-complement.json`, `per-bank-counts.csv`.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG-00 | 0 | 8192 | 0 |
| PRG-01 | 0 | 8192 | 0 |
| PRG-02 | 0 | 8192 | 0 |
| PRG-03 | 0 | 8192 | 0 |
| PRG-04 | 0 | 8192 | 0 |
| PRG-05 | 0 | 8192 | 0 |
| PRG-06 | 1877 | 375 | 5940 |
| PRG-07 | 0 | 76 | 8116 |
| PRG-08 | 1132 | 322 | 6738 |
| PRG-09 | 633 | 1586 | 5973 |
| PRG-10 | 5804 | 318 | 2070 |
| PRG-11 | 2631 | 252 | 5309 |
| PRG-12 | 179 | 0 | 8013 |
| PRG-13 | 32 | 421 | 7739 |
| PRG-14 | 4491 | 904 | 2797 |
| PRG-15 | 3737 | 364 | 4091 |
| CHR00–31 each | 0 | 8192 | 0 |

Toolkit1suspected bug NES-001,0confirmed,0missing,no blockers; no toolkit edits. Structural pass finished, no terminal exhaustion claim; next separate commentary then redirect residual boundaries/roles.

## Round 2 commentary active

Entire prior commentary preserved under analysis/round-2/commentary before fresh preparation. Carried6457 instructions/13802 reviewed code bytes by exact physical instruction identity, retaining prior symbols and explanations. Applied152 new mechanical routine/block descriptions and context-resolved controls across the3126 new instructions/6714bytes. First coherent edited-source verify passed byte-identical (game.asm60cbda4f). New data/affected dependency prose and final scope inventory remain under review; full-current-source handoff is pending. No map edits; final editorial audit reserved.

Round2 dependency/data correction milestone: all new code and data reviewed,152 new code units plus14 bounded data structures;365 code units cover20516bytes with explicit physical intersections. Updated stale dispatch/table/stage/ending/spawn/vector/restore claims and removed old target-unknown notes where destinations are now classified. Distinguished court height/depth/velocity/possession aliases from ordinary entity overlays, named resource reference caches, corrected sprite record order and an older viewport-axis description. Repeated edited-source checks passed byte-identical through46b2c5d2; latest correction batch awaits the fresh handoff check. All3824 scaffold entries reviewed,2130 exact unchanged review records carried;294 unknown spans have notes. Remaining: fresh final verify/read, exact checkpoint and handoff records. No deferred classified range; final editorial audit pending.

## Round 2 current-source readability complete

ROM classification remains85.56% (336446/393232 classified,56786unknown). All20516 code bytes,53786 classified header/vector/PRG data bytes and262144 CHR bytes have current-source explanations. Preserved all3824 scaffold entries with reviewed summaries/source links;365 code units have explicit physical code intersections,14 new data structures have bounded format/consumer notes. Carried13802 prior code bytes and2130 unchanged scaffold credits, reviewed6714 new code and50631 new data bytes. Every294 unknown span has an honest note; no classified readability range deferred.

Corrected changed script26-word extent/handler/callback contracts, complete loader/resource/camera priming and ending path descriptions. Added court player/opponent/ball mechanics and consistent local storage aliases, graphics/palette reference caches, sign-magnitude vector mechanics, sprite/dialogue records and context-resolved controls. Removed obsolete resolved-target uncertainty notes; corrected equipment sprite field order and a prior viewport-axis explanation. Game/actor identities, arbitrary selectors, scene schemas and18 direct targets remain unresolved explicitly.

Fresh final verify passed byte-identical: game.asm510c1f9a65490ea0e6f2a666f5bb75857bb19925579ab7ce9108492784c81a80; symbols.incaff5d9947b8cc89dc7b9d27f0dc9847a61d88f68493a7a1abe7d835120f5f8c3. read refreshed reading-after.asm. Exact verification/scope/checkpoints: analysis/r002-commentary-verification.json, analysis/r002-commentary-scope.json and analysis/r002/commentary/checkpoints.json. Entire prior commentary retained under analysis/round-2/commentary and commentary-live-r001. Map/state/ROM unchanged.

Next separate phase: redirect on questions.md and current unknown complement. Final whole-ROM editorial/archive acceptance remains pending; audit was not run. Toolkit report unchanged:1suspected NES-001,0confirmed bugs,0missing features,no blockers. No toolkit edits, runtime capture, publication or archive preparation.

## Round 2 redirect active

Research attempt `analysis/redirect/r002-20261211-a/`, input `maps/r002-disassembly.json` SHA256a81ee4c08c2983e3cdbd08252a825269531d133a62929484af4df28038a36956;56786unknown/294ranges. Detailed live frontier `checkpoint.json` and findings `results.md` there. All18 direct-control targets decoded; horizontal$d065..d07b signed-add and$d07b..d0c7 stage spawn-init contracts supported. Improved independent static method found189unknown fallthrough roots from accepted instructions; candidate graph1023instructions/2323bytes needs contract review, no classification asserted. Inspecting connected court alternatives and audio/resource patterned data with exact boundaries. No live process; ROM/map/state/source unchanged.

## Round 2 redirect complete — ready combined batch

Research attempt `analysis/redirect/r002-20261211-a/` and compact `analysis/handoff-r002-redirect.md` complete. Ready R002-L01/L02 propose56769unknown bytes(27182Code+29587Data), accepted0; current map remains336446classified/56786unknown/294ranges. If independently accepted,17isolatedRTS bytes remain unknown; exact current/proposed ledgers retained. RAM-bounded indexed writes, audited returns and fixed-window postmapper contexts supported connected screen/court/audio/default/secondary/variant graphs. Corrected96entry overlapping callback table boundary atE3B6; no orphan forcedData. Final code/data manifests conflict-free;6694accepted fetch roots checked, all input/map/state/source hashes match gate. No runtime replay, source/map/state/toolkit edits, publication or archive. Toolkit2issues:1suspected bug,1missing inference feature,0confirmed; no blocker. Next independent disassembly then full-current-source commentary; final editorial audit remains pending. This is not terminal exhaustion.

## Round 3 disassembly active

Restored current verified round2 state; independent review of ready R002-L01/L02 in progress, input336446classified/56786unknown. Frontier and exact checkpoint in `analysis/r003/checkpoint.json`. Reviewed primary graph method and corrected96entry overlapping callback bounds; examining caller return/bank contracts and mixed-data barriers before annotation. Saved broad gameplay evidence reused; no unchanged replay.

Round3 supported batch saved:27182Code+29587Data=56769new bytes, Static. All instruction CPU views retained;17isolatedRTS bytes remain unknown. Independent primary review `analysis/r003/review.md`, exact acceptance `accepted-all.json`, fresh audit `fresh-audit.json`; map.validate passed and map/state exported. Fresh r003-disassembly rebuild verification underway.

## Round 3 disassembly completed — incomplete ROM

ROM classification: 100.00% (393215 / 393232 bytes classified; 17 bytes unknown).

Exact percentage 99.995676852342%. Rounded100.00% does not establish completion:17bytes/17ranges remain unknown. Accepted56769new Static bytes (27182Code,29587Data), both R002-L01/L02 verified structurally. Independent primary contract/context/mixed-boundary review `analysis/r003/review.md`; configured decoder/control/fetch audit `fresh-audit.json`, `control-audit.json`, `rpc.jsonl`; exact acceptance `accepted-all.json`. All CPU execution views retained, prior classifications preserved. Code47698; other classified345517; evidence regions3988/3988. Saved actual fetch union6694starts unchanged, separate execution metric; no new runtime observation.

Fresh verified checkpoint `maps/r003-disassembly.json` SHA256dbd862a0da348cab0257b3fb3ea5cd5a1c618dd71ea074443e85f3a07fd031e4, `generated/r003-disassembly`, `analysis/r003-disassembly-verification.json`: valid map and byte-identical. Map/state saved and exported; input ROM unchanged. Exact per-bank and residual ledger `analysis/r003/classification-summary.json`, `per-bank-counts.csv`, `unknown-complement.json`.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG-00 | 0 | 8192 | 0 |
| PRG-01 | 0 | 8192 | 0 |
| PRG-02 | 0 | 8192 | 0 |
| PRG-03 | 0 | 8192 | 0 |
| PRG-04 | 0 | 8192 | 0 |
| PRG-05 | 0 | 8192 | 0 |
| PRG-06 | 1985 | 6207 | 0 |
| PRG-07 | 0 | 8192 | 0 |
| PRG-08 | 2961 | 5231 | 0 |
| PRG-09 | 633 | 7559 | 0 |
| PRG-10 | 6884 | 1308 | 0 |
| PRG-11 | 7389 | 799 | 4 |
| PRG-12 | 7825 | 357 | 10 |
| PRG-13 | 7331 | 860 | 1 |
| PRG-14 | 5560 | 2632 | 0 |
| PRG-15 | 7130 | 1060 | 2 |
| CHR00–31 each | 0 | 8192 | 0 |

Residuals (each one60byte): bank11 physical$01739e/CPU$b38e; bank11 physical$0173f9/CPU$b3e9; bank11 physical$01796e/CPU$b95e; bank11 physical$017997/CPU$b987; bank12 physical$018934/CPU$8924; bank12 physical$018975/CPU$8965; bank12 physical$01899d/CPU$898d; bank12 physical$0189c7/CPU$89b7; bank12 physical$018f5a/CPU$8f4a; bank12 physical$0190f7/CPU$90e7; bank12 physical$01914e/CPU$913e; bank12 physical$0193e2/CPU$93d2; bank12 physical$019b0c/CPU$9afc; bank12 physical$019f3f/CPU$9f2f; bank13 physical$01a7a1/CPU$a791; bank15 physical$01e3c6/CPU$e3b6; bank15 physical$01fdb0/CPU$fda0.

Existing commentary preserved, now requires full-current-source migration/review on changed map before next redirect. No commentary or redirect executed. Isolated RTS entry/reference/role questions remain; no classification from opcode or nonexecution alone. No terminal exhaustion assessment; current task was one supported disassembly pass. Reused saved late boss/court/industrial/credits evidence; no unchanged replay. Toolkit `analysis/toolkit-issues.md`:1suspected bug NES-001,1missing feature NES-002,0confirmed bugs,no blockers; bounded workaround used, no toolkit edits/archive/publication.

## Round 3 commentary migration checkpoint

Entire round2 commentary preserved under analysis/round-3/commentary. Fresh preparation is byte-identical; exact physical carry retains9583 instructions/20516 reviewed code bytes. Context-resolved control migration and17 honest isolated-$60 boundary notes applied; fresh verify passed byte-identical (game.asm8edf875c, symbols5e6f0254). New11758instructions/27182bytes remain pending with complete exact inventory analysis/r003/commentary/new-code.txt. Mechanical units now drafting by bank, with no new-code completion credit assigned. Final editorial audit pending; no structural map/state edits.

Round3 commentary:78new mechanical units applied through bank10, fresh byte-identical verify game.asm791c30e5. Persisted further bank11 court/actor unit prose through CPU$bd87 physical$017d97. Latest117unit batch found duplicate labels when restoring prior data annotations and a new unit-name collision; correction persisted before retry. Exact new-code inventory retained; banks12–15 and inherited small fragments/changed dependencies remain pending. No commentary handoff/completion claimed.

Round3 commentary durable checkpoint:172new units applied and byte-identical verified ecb6570e; court-overlay correction verified063d7e96. Current batch203units applies bank12 mechanics through$8bc2; saved draft continues through$90c9. Broad actor names remain mechanical. Full scope remains pending with exact machine ranges in analysis/r003/commentary/checkpoints.json; no successful commentary handoff yet.

Round3 commentary:236new unit batch passed byte-identical b8bc2fe8. Draft now covers bank12 remainder and bank13 coupled-motion continuation through$a1ae (next$a1b2 physical$01a1c2). Applying coherent all-unit/canonical-alias correction next; exact final batch result will be recorded. Full current-source readability remains active/pending, with fresh scaffold review still pending and no new final credit.

Round3 commentary current durable verification:262new mechanical units applied through bank13$a1ae, canonical generic aliases and scoped board/court overlays; fresh byte-identical ca7718ab (symbols50b95772). Exact remaining undrafted physical range list/count and hashes refreshed in analysis/r003/commentary/checkpoints.json. Next bank13$a1b2 physical$01a1c2; resume.md records all pending work and reproducible apply/refine path. Full current-source readability remains pending with no final new-code credit; commentary continuation required, no redirect or successful handoff.

Round3 commentary resumed:274unit batch fresh verified ff96d656. Saved draft continues through bank13$ba1f contact/cooldown helper; next$ba7f. Intermediate source batch applies306units. No final review credit or successful handoff; same commentary scope remains active.

Round3 commentary308unit intermediate verification passed aec2f6ef. All bank13new mechanics drafted; fixed-bank14draft now through$dfc9/$e000, next bank15$e05b physical$01e06b. No final coverage credit yet; consistency/data/dependency work remains after bank15draft.

Round3 commentary all427new mechanical units applied, byte-identical2f823264.0undrafted new instruction bytes; consistency, small inherited fragments, concrete prior dependency corrections, table/field aliases, data annotations and exact coverage/scaffold review remain pending. Checkpoint now reflects current work; same phase continues.

Round3 commentary full current-source consistency/coverage gate completed: all47,698code bytes credited by exact instruction ownership (including cross-bank branch/RTS boundaries),0uncovered classified code bytes;792code units,19data units,4,005reviewed scaffold regions and3,531exact prior scaffold credits preserved. Concrete old dependency claims and scoped fields/table aliases corrected;17isolatedunknown notes retained. Edited batch byte-identical bb4a3321. Final fresh verify/read and scope checkpoint/handoff next; no final audit.

Round3 commentary complete: all47,698Code/83,373classified header-vector-PRG Data/262,144CHR bytes reviewed,17unknown explanatory notes preserved.792code units/19data structures/4,005reviewed scaffold entries,0uncovered classified code bytes; valid20,516prior code/3,531exact scaffold credits preserved. Fresh byte-identical final bb4a3321/symbols039628b1 and reading refresh completed. Scope, checkpoint and analysis/handoff-r003-commentary.md saved. ROM remains393215/393232classified; final editorial/archive audit pending, no structural completion claimed.

Round3 redirect active: unique attempt analysis/redirect/r003-20261211-a. Current checkpoint dbd862a0;17single-byte60 residuals. Exact current-source contexts saved; local control/entry versus noncode role, alternate table boundaries and primary rejection review planned. No replay or classification edit.

Round3 redirect complete terminal-INCOMPLETE candidate for coordinator inspection: analysis/handoff-r003-redirect.md; unique attempt r003-20261211-a.0proposed/0accepted bytes;393215/393232classified=99.995676852342%,17unknown isolated60bytes exactmap-complement reconfirmed. Primary21,341instruction/47,698byte physical direct/relative and indexed-read audit,96/39/21/4table targets,30caseJMP/RTS comparator saved; compact rejection review evaluates all17local claims/strongest competitors, no universal caller prerequisite. Damage typec2 read possibility expressly retained without invented194-entry table extent. No useful changed test; prior broad scenarios reused. R003-L01 rejected-current-evidence; old verified leads preserved. ROM/map/source unchanged; final editorial Unknown-prose fix and finalaudit pending, issue persisted. Coordinator must assess reasoning before accepting terminal stop.

## Coordinator terminal handoff — INCOMPLETE ROM

Three sequential rounds and final editorial acceptance finished. ROM classification: 100.00% (393215 / 393232 bytes classified; 17 bytes unknown). Rounded percentage is not ROM completion. Coordinator primary-evidence rejection review accepted terminal incomplete; no ready leads/no blockers. Final editorial audit and fresh byte-identical verification passed; source/reading hashes checked. See analysis/terminal-handoff.md and analysis/final-acceptance.json. Archive selection prepared only; no archive/cleanup/publication.
