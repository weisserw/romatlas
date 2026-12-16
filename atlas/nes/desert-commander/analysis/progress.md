# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Baseline established: maps/baseline.json; generated/baseline; analysis/baseline-verification.json confirms byte identity. Classification store remains analysis/state.json (initially empty). Live RPC helper: analysis/round1-disassembly/rpc.py, transport ledger rpc.jsonl. Effective startup banks [0,1,14,15], reset $FFED physical $1FFFD; NMI $E8E9 physical $1E8F9; IRQ $F74E physical $1F75E. First discovery (discovery-first.json) 1,275 instruction/context candidates, not yet annotations. Splash captured title.ppm/png. Bounded progression active; no ROM changes. Current phase only, commentary/redirect pending.

Round1 interim update: title identifies Desert Commander (English, Kemco ©1989), manual sources and controls saved in gameplay.md. Mode menu naturally reached at frame1113 after corrected buttons-array Start. Shared button/pressed protocol form silently released input; NES-001 documented. Durable frame993 snapshot mode2.snapshot.json plus120 no-input frames reproduces mode menu. First RPC process ended unexpectedly before scenario snapshot; restart from durable snapshot, preserving saved startup contextual evidence; do not treat its lost in-memory trace as retained evidence.

Transport clarification: second helper restart caused by own request-file partial-read race, fixed with atomic replacement and parse retry in rpc.py; not a toolkit defect. Same durable snapshot replayed; no evidence discarded.

Mode menu confirmed; short2-frame Start did not leave it, A10 did not leave it, Start10 accepted. SELECT LEVEL screen captured select-scenario2.png atframe1407; durable select-level.snapshot.json enables freely selectable scenarios. Use10-frame presses plus90 neutral frames for screen transitions; short pulses may miss menu polling. Scenario menu itself exposes allfive manual-listed scenarios.

First Battle mechanics visually verified: A opens Headquarters status/command panel (Movement/Attack/Power/Charge), first-command.png; Select opens force totals/sound-selection screen first-statistics.png, switching effective banks[2,3,14,15]. B/Start route returned to tactical engine bank12/13 (first-overview.ppm; interpretation pending screenshot review). Normal scenario exploration continues for remaining4 battles using explicit selector menus; snapshots and per-scenario contexts persisted by visit_levels.py.

Later scenario progress: Way to Victory battlefield confirmed level2-battle.png; Offense & Defense battlefield confirmed level3-battle.png, distinct terrain and unit placement. Natural menu routes use select-level snapshot +1/+2 Down pulses, then default-force Start and bounded330-frame initialization. Replays restore natural emulator state and reassert buttons; no RAM modifications. First-level A opens command, Select statistics; ending not yet visited. Contexts-level2.json already persists cumulative runtime fetch evidence (other copies will be merged). Long multiscenario client was interrupted after level3 initialization, resumed same live state without rerunning it.

All5 scenarios now visibly visited by natural menu selection: First Battle, Way to Victory, Offense & Defense, Bloody Battle, North African Front. level2/3/4/5-battle images show distinct unit placements/terrain; durable snapshots and exact selector routes retained. Command panel verified again in Offense & Defense (level3-command.png) and North African Front (level5-mechanics.png). Bounded A/B/Start probes in each later scenario recorded actual engine fetches; do not claim overview rendered where screenshot caught command/fade. Practical terminal shortcut test active: manual-supported Controller2 force customization, testing whether removing enemy HQ is permitted, no RAM guessing.

Interim classified checkpoint pass-001-final byte-identically verified (analysis/pass-001-final-verification.json). ROM classification: 71.43% (187271 / 262160 bytes classified; 74889 bytes unknown). 260 evidence-bearing regions:6713code,180558non-code. One more bounded tactical movement/attack-menu probe is active before handoff, because command UI alone does not exercise unit movement/combat systems. This remains the same single disassembly pass.

## Round 1 disassembly complete — incomplete ROM

ROM classification: 72.10% (189005 / 262160 bytes classified; 73155 bytes unknown).

Exactly one substantive disassembly pass completed. Current store analysis/state.json and map maps/current.json match checkpoint maps/pass-001-handoff.json. Verification analysis/pass-001-handoff-verification.json: ok=true, byte_identical=true; generated/pass-001-handoff. Map SHA256 8883835c39b044f2df6b9b156732b3785b1cc9ad91b183ce0c1a61569329bbe4. Baseline and all intermediate checkpoints preserved. ROM SHA256 rechecked unchanged 1cd7a5fa9dde52db39e3851fcdafd8b1f98f42a46100af57fb290974a78f2617.

Classified 8447 code bytes and 180558 non-code bytes in 370 evidence-bearing regions; annotation evidence coverage is 370/370 regions. Provenance totals: Observed 7207 bytes, Static 181798 bytes. Actual saved runtime root coverage: 3698 distinct physical opcode starts in 4779 contextual records; this is separate from classification. No RAM/register edits were performed; scenario restores retain natural provenance, and static handlers do not claim natural selection.

Substantial gains: validated vector/context graph, all128KiB CHR as image storage, exact maximal uniform PRG non-code runs (49,452bytes), header16bytes, vector6bytes, inline dispatch12bytes. Tactical movement/attack-selection slice added1682bytes; connected six-entry dispatch handler/record-clear contracts added52bytes. Handler slice128008 onward is already partly classified; no pointer-only code claim. Table extent/role is separately grounded by return-address consumer and exact next-function boundary.

Gameplay: allfive scenarios visibly visited (scenarios.json). FirstBattle HQ command panel, force statistics/music menu, movement destination selection and confirmation exercised. Later distinct scenarios and command panels sampled. move-range.png, move-target.ppm, move-executed.png show the movement route; attack-target.png captures subsequent next-unit/attack-menu attempt. No successful combat animation or victory/ending observed. Practical terminal shortcut force-customization attempt changed bookkeeping but did not establish HQ removal or victory predicate; clean snapshot restored. Investigation ledger explains the withdrawn decrement interpretation.

Bounded stopping rationale: title/menu/scenario/command/force/movement systems now have reproducible representative routes. Repeating these has low new prospect. Successful combat/terminal exposure needs a tactical unit-record/position/victory RAM contract; no known safe state patch or direct battle encounter recipe was established. Redirect should derive that contract from bank12/13 control/data flow, then use targeted RAM edits from clean snapshots. Other productive redirect tasks are return-address dispatch stream records and bank-context pointer dispatch at physical129055/129098; current graph records precise barriers. This is an easy-gain handoff, not terminal exhaustion or a complete rejection review. No universal missing-caller requirement imposed; nonuniform unknown PRG remains ambiguous after this bounded initial pass.

Exact unknown complement and per-bank counts: round1-disassembly/counts-final.json. Current source commentary has not run; semantic labels and readable behavior remain next phase. Toolkit: one confirmed documentation/API validation bug NES-001; no blocking bug, no toolkit edits. See toolkit-issues.md. Disk checked30GiB free; exploratory evidence roughly100MiB scale, no deletion/cleanup.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|0|0|0|8192|
|PRG01|0|2159|2159|6033|
|PRG02|0|0|0|8192|
|PRG03|82|6445|6527|1665|
|PRG04|0|0|0|8192|
|PRG05|0|5901|5901|2291|
|PRG06|240|1789|2029|6163|
|PRG07|0|3856|3856|4336|
|PRG08|0|5449|5449|2743|
|PRG09|0|6272|6272|1920|
|PRG10|32|0|32|8160|
|PRG11|333|5845|6178|2014|
|PRG12|2413|0|2413|5779|
|PRG13|1534|1259|2793|5399|
|PRG14|424|7045|7469|723|
|PRG15|3389|3450|6839|1353|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 1 commentary complete — current-source readability

Input/output structural checkpoint maps/pass-001-handoff.json unchanged (SHA256 8883835c39b044f2df6b9b156732b3785b1cc9ad91b183ce0c1a61569329bbe4), as are analysis/state.json and maps/current.json. ROM classification remains 72.10% (189005/262160;73155 unknown). Local commentary prepared and all source reviewed:8447 code,180558 non-code,502 scaffold entries,132 semantic units with exact bank-context fragments and meaningful routine/control/data explanations. Existing labels/evidence remain aliases; new RAM/hardware/record symbols retain exact addressing widths. Unknown raw ranges are explained without new decoding. No remaining classified readability backlog.

Fresh verification analysis/pass-001-commentary-verification.json: ok=true, byte_identical=true. Source commentary/source/game.asm SHA256 6a8f2506557bca34472a6097106fe160a8a0e5f4102536a25333a3bc125230b4; refreshed commentary/reading-after.asm. Assessment/checkpoint/handoff in analysis/round1-commentary/. Source fixes were editorial only: duplicate boundary label corrected, ROM read distinguished from MMC1 write, reused scratch and controller-input contract clarified. Final editorial audit remains pending. No structural classification, runtime exploration or toolkit change in this phase.

Consumed evidence/lead IDs R1-D01/D02/D03 and R1-R01/R02; produced R1-C01/C02 ready extensions and R1-C03 secondary semantic question. Records establish unit arrays/working copies and audio/banked-call contracts; health/victory and table extents remain uncertain. Continue redirect using compact handoff; do not repeat unchanged prior menu tests. NES-001 unchanged, no new toolkit issues. No archive, cleanup/deletion, publication or goal-status change.

Round1 redirect active: unique attempt `analysis/redirect/round1-20261203-a/plan.md`, configured API/rpc and saved decode evidence. Health+6 proven via damage/removal/resupply consumers;0500 is HQ auto behavior rather than established victory flag. Working combat prerequisite: selected/target records, banked50 physical10/11; clean battle snapshot/RAM retained. Map/source/checkpoint unchanged; research not exhausted, coherent and independent avenues still underway. Exact live frontier in plan and subsequent evidence.

Redirect checkpoint: combat animation and victory terminal screen now visited artificially with exact contracts; see redirect/round1-20261203-a/ending-entry-contract.json and ending-late-5.png. All supported major connected graphs and independent audio/scenario/graphics data inspected. Draft69051byte proposals pending independent disassembly; current actual classification unchanged72.10%,73155unknown. Continuing4104byte residual bounded static review within same redirect.

Round 1 redirect complete: ready R1-X01..X06, handoff at redirect/round1-20261203-a/handoff.md. Authoritative proposal-manifest.json proposes 73144 unknown bytes (24306 code, 48838 data), 11 unproposed. Accepted classification remains 189005/262160 (72.10%), 73155 unknown. Corrected F7F5 inline boundaries supersede older draft graphs. Fresh source verification byte-identical; map/source hashes unchanged. Combat/victory visited artificially; five earlier natural battles retained. Next independent disassembly review must validate roles, bounds and contexts, then full commentary. Not terminal exhaustion.

Round 2 disassembly active: independent graph decode verified14,588 records; structural review at round2-disassembly/structural-review.md. Two overbroad Data claims corrected locally:51924..51988 and101300..101458 are supported sibling/consumer Code (+222code versus proposal). Single00 physical32783 retained unknown; prior11residuals retained. Supported connected batch73143bytes pending annotation/save/checkpoint; no gameplay repeats or toolkit edits.

## Round 2 disassembly complete

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

Accepted73143bytes (24528Code/48615Data) in393new Static regions, preserving all370prior regions exactly; total763regions,32975Code/229173non-code. Active manifest independently reviewed, all14588graphinstruction records redecoded with exact contexts. Local corrections:64byte menu attribute routine51924..51988 and158byte heading renderer101300..101458 were incorrectly proposed as Data; classified Code using sibling and consumer/control contracts. Single00 physical32783 rejected as Data and retained unknown. Prior11residuals retained:9720+1,84172+1,84229+1,100081+3,104226+1,131078+4. Review/corrections/annotation records in round2-disassembly/.

R1-X01..X06 verified with localized corrections; preserved prior natural five-scenario exploration and artificial combat/victory evidence, no unchanged gameplay reruns. Naturalcaller/reachability not asserted by static gain. Existing scenario checklist remains current. No obvious useful runtime continuation for isolated residuals; uncertainty and exact missing structural constraints at round2-disassembly/structural-review.md. This is an incomplete easy-gain handoff, not terminal exhaustion. Full current-source commentary required for new classifications.

map.validate passed. Fresh checkpoint maps/pass-002-disassembly.json and generated/pass-002-disassembly/; verification analysis/pass-002-disassembly-verification.json. Configured binary used throughout; input unchanged. Counts/per-bank/unknown ledger round2-disassembly/counts-final.json. Toolkit NES-001 remains in toolkit-issues.md; no new toolkit issues found. No toolkit edits, archive, cleanup/deletion, publication or goal status. Disk approximately30GiB free.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7701|8191|1|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3852|8188|4|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 2 commentary — active

Prepared expanded source with a complete preserved prior-commentary snapshot and 370 carried classified reviews. Initial merge rebuilt byte-identically. Full routine/branch/format review of the new 73,143 bytes remains active, including 24,528 code bytes. Exact frontier is in [round2-commentary/checkpoint.json](round2-commentary/checkpoint.json); phase remains commentary until all current-source readability is complete. Twelve unknown bytes retain explicit ambiguity.

Round 2 commentary continuation checkpoint: all newly classified bank-zero code is explained; prior 8,447-byte code review credit remains valid. Total exact reviewed code is 12,342 / 32,975 bytes, with 20,633 code bytes still pending. Full remaining code/data fragments are in round2-commentary/checkpoint.json. Fresh source verification is byte-identical; reading copy refreshed. Phase remains commentary, with no redirect or completion gate authorized by this partial checkpoint.

## Round2 current-source commentary gate and redirect checkpoint (2026-12-03)

Commentary complete:32975Code,229173non-code,714semantic units,770scaffold rows,0pending. Source SHA97eb3fb6bb429662fa35bbbc552fe210a01b564d59c6b853fb7907bc7cacc0c3; analysis/round2-commentary/checkpoint.json and latest-verification.json confirm byte identity.

Redirect analysis/redirect/round2-20261203-a investigated exact12byte complement and documented high-bit selector producers. Ready leadR2-R01 proposes32783one-byte StaticData: bank-aware configuration LDA$BFFF directly consumes it. No accepted bytes/map/source changes. Fresh source verification passes. Read results.md/handoff.md/checkpoint.json there. Next independent disassembly review; final editorial remains pending. No terminal exhaustion claim.

## Round 3 disassembly complete

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

R2-R01 independently verified and accepted: physical32783 one byte Static Data, ConfigurationBankGateByte. Exact consumer AD FF BF F0 14 at physical25627 CPU$A40B in PRG[2,3,14,15]; BEQ next$A410+$14=$A424. Corrects prior prose F0 12, preserving immutable history. Direct ROM consumer proves one-byte gate role; original purpose/natural reachability unresolved. All763 prior regions preserved exactly; total764regions,32975Code/229174non-code. Exact residuals:9720+1,84172+1,84229+1,100081+3,104226+1,131078+4. See round3-disassembly/structural-review.md and counts-final.json.

Existing natural five-battle and artificial combat/victory evidence reused; no unchanged runtime repetition. No further connected unclassified extent supported. Incomplete easy-gain handoff, not terminal exhaustion. Next separate current-source commentary must reconcile newly accepted byte and stale Unknown explanation; maintained source remains unchanged SHA97eb3fb6bb429662fa35bbbc552fe210a01b564d59c6b853fb7907bc7cacc0c3. Final editorial pending.

map.validate passed; fresh checkpoint maps/pass-003-disassembly.json and generated/pass-003-disassembly verified ok=true,byte_identical=true in analysis/pass-003-disassembly-verification.json. Input unchanged. Toolkit report analysis/toolkit-issues.md retains NES-001; no new toolkit issues found. No toolkit changes, cleanup/deletion, archive, publication or goal status. Disk29GiB free; no disposable scratch/captures created.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7702|8192|0|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3852|8188|4|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|


Round3 redirect: current-source gate complete; exact11unknown retained. Corrected generic-data inference for vector-adjacent131078+4 compared independent endpoint/hardware alignment with accepted11367+4 generic repeated-word criterion. R3-R01 ready, accepted0/proposed4; all other concrete avenues assessed with localized insufficiencies. Fresh byte-identical verify; source/map/state/ROM unchanged. See analysis/redirect/round3-20261203-a/handoff.md. Not terminal exhaustion.

## Round 4 disassembly complete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Accepted R3-R01 physical131078+4 generic Static Data. Independent reset JMP endpoint, hardware NMI word boundary and aligned triple E8E9 repetition support the exact interval; legal SBC decoding supplies no competing supported code contract. No extended-vector table, generator, observed read or natural use claim. See round4-disassembly/structural-review.md and counts-final.json. All764 prior regions preserved; 765 regions total,32975Code/229178non-code. Remaining9720+1,84172+1,84229+1,100081+3,104226+1 remain locally ambiguous. No other interval forced.

Existing all-five-battle natural and artificial combat/victory evidence reused; no useful changed runtime question. Easy-gain handoff incomplete, not terminal exhaustion. Separate commentary next must reconcile newly classified four bytes and stale Unknown explanation near source26200; maintained source SHA3850efa9c8b189e05df8cdda0635fb1d408690193e2025c094a0c36b65f494cc preserved. Final editorial pending. Fresh map.validate and checkpoint pass-004-disassembly verify ok=true/byte_identical=true; map SHA6f0dd4d3cbd72fd47a08f9c83c30c8027144eb0ac4a69943f161a9c2462f5fec. Input unchanged. Toolkit report analysis/toolkit-issues.md retains NES-001; no new toolkit issues found. No toolkit edits, cleanup/deletion, publication, archive or goal status. Disk29GiB free; no disposable scratch directory/captures created.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7702|8192|0|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3856|8192|0|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Final editorial acceptance — terminal INCOMPLETE classification

Readability/editorial accepted for770 scaffold rows,715 preserved semantic units plus210 explicit continuation records (925 total). Reconciled source locations and empty Code-row attachments without losing review credit; exact32975 Code bytes covered with matching physical/bank fragment contexts. Concrete source changes remove redundant scratch disclaimers and use established viewport-bound symbols/behavioral branch names, retaining source line count and byte identity. Full prior commentary preserved at analysis/final-editorial-acceptance/prior-commentary.

Fresh supported audit passes ok=true/byte_identical=true and refreshes reading-after; read-only archive editorial status complete=true. Details: commentary/editorial-audit.md and analysis/final-editorial-acceptance/checkpoint.json. Classification remains terminal INCOMPLETE262153/262160,7 Unknown bytes at9720+1,84172+1,84229+1,100081+3,104226+1, separately accepted by coordinator rejection review. No whole-ROM completion claim. NES-001 retained; no new toolkit issues found. No toolkit edits, cleanup/deletion, archive/publication or goal status.


## Coordinator terminal handoff — justified incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown). Whole-ROM classification remains incomplete. Four sequential phase rounds ended at pass-004-disassembly; current-source readability and final editorial audit passed, with fresh byte-identical verification and refreshed reading copy. Coordinator inspected the final rejection reasoning and primary artifacts; no useful corrected method remains on unchanged premises. No blocked work is represented as success. See [final handoff](final-handoff.md), [coordinator rejection review](coordinator-rejection-review.md), and [final editorial acceptance](final-editorial-acceptance/handoff.md). Final archive-options/document inventory is preparation only; no archive, cleanup, deletion, publication or toolkit edit occurred.

Final archive-readiness follow-up: read-only ROM-free recipe validation detected a stale generated source/mapping.json, preserved it and reconciled it to the exact validated current map. Maintained assembly unchanged. Supported editorial audit was rerun successfully; read-only recipe validation now accepts every source file. No archive lifecycle was called. Final completion audit and document inventory pass with seven bytes still Unknown.


## User-directed seven-byte fallback disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The exact prior complement was verified before mutation: 9720+1 (PRG01), 84172+1 and 84229+1 (PRG10), 100081+3 and 104226+1 (PRG12), seven bytes total. The user exception authorized generic Data of unknown meaning with Manual provenance only when the complement was at most ten bytes. Five supported map.annotate calls added IDs 766–770; all 765 prior regions are unchanged. This achieves classification under that explicit fallback exception, not new evidence-backed structural proof for those seven bytes. Historical code-versus-data ambiguity remains unresolved. No semantic labels, execution views, natural reachability or specific format claims were added.

Prior practical inspection is retained in ../redirect/round4-20261203-a/rejection-review.md, its primary-source-extracts.txt and residual-ledger.json, and ../coordinator-rejection-review.md. Four isolated RTS bytes compete with separator/storage interpretations; the three-byte LDY-zero/RTS sequence competes with a retained return stub. Existing tail transfers, selected predicate arms and return-consuming dispatcher explain why ordinary flow does not establish their role. The user's manual fallback overrides leaving these exact bytes Unknown; it does not overturn those observations. No redirect research or gameplay repetition occurred.

Evidence: complement-before.json; api-describe.json; rpc.jsonl; prior-regions-preservation.json; counts-final.json. map.validate passed. Saved analysis/state.json and maps/current.json; fresh maps/pass-006-user-fallback.json and generated/pass-006-user-fallback verify ok=true, byte_identical=true in ../pass-006-user-fallback-verification.json. Map SHA256 963f4dad8e8ea4ecbe7522eb8320b8b56ddcf3398e08e5007c860222490f161b. Input ROM SHA256 unchanged. Code 32975 bytes; non-code 229185 bytes (including seven Manual fallback bytes).

Initial annotation attempt used a nonzero new ID, was rejected atomically with “unknown region id,” and did not mutate saved state. The accidentally advanced pass-005-user-fallback checkpoint preserves the unchanged pre-fallback map and successful byte-identical verification; it is historical evidence, not the final checkpoint. Retried using documented id=0 allocation successfully. This was a local API usage mistake; no new toolkit issue. NES-001 remains in ../toolkit-issues.md.

No toolkit edits, deletion/cleanup, archive, publication, commentary or final editorial audit performed. Prior terminal conclusions and checkpoints preserved. Separate commentary/editorial phases must reconcile the maintained source and review state with these Manual annotations; other blockers remain blocked. Disk had 29 GiB free; no scratch capture batch was created.


| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5316|8192|0|
|PRG02|4508|3684|8192|0|
|PRG03|490|7702|8192|0|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5141|8192|0|
|PRG11|911|7281|8192|0|
|PRG12|7790|402|8192|0|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3856|8192|0|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## User-fallback current-source commentary complete

All 262160 classified bytes have current readability coverage: 32975 Code, 229185 non-code including seven Manual user-fallback bytes of unresolved meaning. Preserved full prior commentary before migrating baseline at analysis/round-5-user-fallback-commentary/prior-commentary. All 765 prior classified review rows and 925 unit records carried exactly; five raw interval notes/rows and affected adjacent comments now describe Manual generic Data honestly. Current map/state/baseline/source mapping agree; 770 reviewed rows, 1905 valid references, exact physical/bank-aware Code coverage. Fresh supported verify byte-identical, source SHA256 1ce257627a0fd2d88a563be8aa6a5258db4b0bf1aa69777e243c7a66f4ff0713; reading copy refreshed. No remaining readability gap. Final editorial acceptance pending for separate final worker; no audit in this phase. Handoff: analysis/user-fallback-commentary/handoff.md. Historical seven-byte structural ambiguity is not overturned. No toolkit changes, redirect research, cleanup, archive or publication.


## Recovery final coordinator acceptance

Separate sequential workers completed user-fallback-disassembly, user-fallback-commentary and user-fallback-final-acceptance. Classification is 100.00% (262160/262160; zero Unknown), including exactly seven Manual fallback bytes separately disclosed in [manual-fallback.md](manual-fallback.md). Exact intervals and prior ambiguity/authorization remain retained there and in the disassembly handoff; prior evidence and terminal conclusions are preserved. No residual redirect research occurred.

Full current-source commentary and strict final editorial audit pass: 770 rows, 925 units, 1905 references, exact 32975 Code-byte coverage with physical bank context. Fresh final source verification is byte-identical; reading copy refreshed. Final checkpoint pass-006-user-fallback validates and rebuilds byte-identically; current state/map/source mapping agree. Final review corrected one stale adjacent comment without changing bytes. Read-only editorial status complete and in-memory source-recipe reconstruction pass; no archive lifecycle ran. See [final acceptance](user-fallback-final-acceptance/handoff.md) and [final conclusions](final-handoff.md). Final archive document selection is reconciled to every Markdown path; no evidence removed. NES-001 remains nonblocking, no new toolkit issues found. No toolkit edits, archive, deletion, cleanup or publication.
