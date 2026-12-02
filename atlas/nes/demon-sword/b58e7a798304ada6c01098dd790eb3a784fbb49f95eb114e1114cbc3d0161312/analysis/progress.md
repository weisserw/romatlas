# Disassembly progress

Round 01, phase disassembly, in progress. Verified raw baseline established at maps/baseline.json and generated/baseline (analysis/baseline-verification.json). Input SHA256 unchanged. Internal map initially empty.

Frontier: bounded reset/NMI/IRQ vector discovery saved analysis/round01/discover.json (20 candidates, no budget exhaustion; MMC1 context [0,1,14,15]); inspect and confirm. Startup emulator experiment currently running with bounded frame/CPU/time budgets; see analysis/round01/driver.py and rpc.jsonl. Next: inspect title/gameplay, observed code contexts and CHR structure, then broad progression shortcuts. No consumed leads (initial ledger empty). No toolkit issue confirmed.

Batch update: header, all 128 KiB CHR graphics and vector bytes classified; boot/title accepted fetch roots plus direct static continuations annotated and validated in analysis/state.json, exported maps/current.json. Initial classified bytes: 132558 / 262160 (50.56%); unknown 129602. Code candidates inspected with overlap rejection (none accepted merely as pointers), evidence in contexts.json, connected-all.json and classification-groups.json. Full CHR montage confirms coherent graphics/font patterns. No checkpoint for this intermediate map yet; baseline remains verified.

Current frontier: full title reads DEMON SWORD (round01/entered.png); long intro means prior Starts preceded ready title. game.py now waits from frame822, then starts game, short traced observations and durable game.snapshot. Research hypotheses RAM stage $57, health $7E, lives $7D recorded in gameplay.md with URLs. Need confirm stage transition and attempt representative stages/final/ending, then update connected code classification, data-pattern inspection and final verified checkpoint. The repeated empty discovery page loop was a driver pagination mistake, stopped and corrected; rpc.jsonl retains all attempts. Existing scratch/evidence preserved; no cleanup.

Natural gameplay now confirmed in correct-game.png after using NES-specific input shape `{buttons:["start"],port:1}`. Prior button/pressed requests silently released inputs; preserved as issue NES-001 (documentation/API validation), workaround confirmed. Representative movement/sword/dart/jump/pause inputs run in progression.py. Stage RAM $57 independently bounded 0..6 by INC/CMP #7/wrap logic (aligned-0x1deb0.json); fixed-bank top-level DDF5 stage reinit identified from stage-completion JMP and decoded contract (contract-0x1dded.json). progression.py branches from correct-game.snapshot, patches stage2/4/6, health/lives and PC DDF5/SP255, then inspects actual execution and screens. These are artificial-state observations, not natural reachability.

Resource batch: inspected complete banks0-7 byte-pattern image plus starts/tails and available roots. Their last64-byte repeated reset/vector stubs were excluded from data and independently classified code/data; 16,320-byte generic resource payloads per 16 KiB pair classified Data. Two additional uniform FF runs bounded by resource/reset boundaries classified Data. resources.py records exact annotation evidence. State/map updated and validated. Frontier: inspect stage outcomes as progression.py completes; exercise final/ending transition practical shortcut; classify combined observed/static connected code, validate/verify final pass checkpoint, persist per-bank counts and handoff. No cleanup performed; repeated RPC history remains local scratch.

## Round01 completed checkpoint

ROM classification: 84.04% (220315 / 262160 bytes classified; 41845 bytes unknown).

Incomplete. Verified checkpoint pass-001; maps/current.json and analysis/state.json match saved evidence. Counts: code 7096, data 82147, image 131072; 153 unknown physical intervals. Per-bank counts and exact complement: round01/counts.json; full table and compact phase handoff: disassembly-round-01.md. Current phase frontier: disassembly done; coordinator commentary then redirect R01-L001–003. Gameplay: natural Bamboo Forest mechanics/pause, artificial temple/final-stage visits, stage4 failed init attempt, final-script transition attempted without confirmed credits. One toolkit documentation/API validation issue NES-001; workaround buttons-array confirmed, not blocked. No consumed leads; produced R01-L001–003. All local records/snapshots retained; no cleanup or toolkit modifications.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 32 | 8160 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 32 | 8160 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 32 | 8160 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 32 | 8160 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 32 | 8160 | 0 |
| PRG 10 | 973 | 0 | 7219 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 799 | 0 | 7393 |
| PRG 13 | 1183 | 0 | 7009 |
| PRG 14 | 3076 | 0 | 5116 |
| PRG 15 | 905 | 371 | 6916 |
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

## Round01 commentary completed

Full current-source readability completed across all 422 code fragments, 19 data regions and CHR storage; unknown intervals explained without classification changes. 595 scaffold entries reviewed, 37 compact units; no naming/comment backlog. Fresh byte-identical commentary verification passed and reading copy refreshed. Handoff: commentary-round-01.md; limits/redirect proposals: ../commentary/uncertainties.md. Structural checkpoint remains pass-001 (84.04%, 41,845 unknown bytes in 153 intervals). Final editorial/archive audit pending; no toolkit edits or archive/cleanup. Coordinator redirect is next.

## Round01 redirect active — r01-static-contracts

Research only; checkpoint pass-001/map/source unchanged. Fixed service descriptors at physical 0x1fe03 encode 22 bank-5 and 26 bank-6 pointer records, with local pointer headers and known restoring wrapper E4E2. Bounded bank-aware exploration now exposes ordinary RAM-write/call continuations omitted by conservative discovery (which stops all mapper-1 JSR and indexed stores). Preliminary connected candidates cover 15,060 currently unknown bytes, with no BRK/KIL or existing non-code overlaps; these are proposals requiring contract review, not accepted classifications. Following 28 concrete inline dispatch frontiers and associated handlers before combined handoff; fixed helper/forwarder and generic pattern avenues are also in scope. Durable frontier/evidence: redirect/r01-static-contracts/; 1.0 GiB disk free. Runtime stage/ending recipes remain to inspect after static prerequisite resolution.

Redirect frontier update: connected static walk now 23,620 new candidate code bytes (15,852 context-specific instructions, no residual queue, no instruction overlaps/accepted-data conflicts/BRK/KIL), plus 26 bounded inline tables. New primary constraint: audio event loader E388 selects bank6 and indexes $8100 by four. All 133 complete descriptors at physical0x18110..0x18324 independently match eight stride-$15 RAM track offsets and sequence pointers; minimum encoded sequence origin $8314 exactly equals descriptor endpoint. Generic resource/audio-pattern prefixes and uniform suffixes under role inspection; no classification changes. Corrected DDEE stage4 reached distinct snow/mountain scenery and exercised movement/jump/sword (stage4.png). Direct DF1A experiment replicated a sprite-zero wait trap; following actual DE73 completion preamble with RAM44=$85 disables NMI/rendering and clears busy state before selecting final branch. This enters bank6 B350 scene contract (ending-contract-2.png), waits on RAM49 sign, and NMI scene states advance through timer-driven handlers. Continuing saved scene rather than repeating broken direct-entry wait. Fixed jump-table forwarders, seven-entry timer dispatch, password decoder's finite CPU-RAM destination table and HUD AND03 dispatch inspected together; remaining concrete runtime/structural frontiers retained in attempt files.

## Round01 redirect completed — combined ready batch, nonterminal

Handoff:redirect-round-01.md. Ready leads R01-L001/L003/L004/L005; L002 investigated/corrected stage4 visited. Proposal36801 currently unknown bytes:24331 code,12084 data,386 pointers;5044 hypothetical residual if all accepted. **Accepted current counts/map/checkpoint remain unchanged**220315 classified/41845 unknown153intervals. Exact proposal ranges/instructions/contexts/data slices and full complement ledger saved under redirect/r01-static-contracts. Corrected known-BNE palette exclusion and independent BF45 object-motion contract retained. Ending terminal end marker 完 observed after supported DE73 preamble and counter shortcuts; finish.png/snapshot preserve outcome, no natural-route/credits claim. Stage7/8 special-state producer resolved statically; gate initialization prerequisite and diminished stage-variant prospects documented. No terminal exhaustion asserted. Next independent disassembly, full commentary, redirect. Existing toolkit NES-001 only; no new issue/blocker, no toolkit changes/archive/publish/deletion/cleanup. All structural baseline/source/ROM hashes recorded in handoff-hashes.json.

## Round02 disassembly active — independent contract review

Resumed pass-001 without baseline rerun. Primary E4E2 wrapper inspection confirms caller selector0111 is pushed before E581 bank change, local8000/Y pointer is called through E506, result saved51, original selector popped/restored, then result returned. E509 similarly restores bank and flags. E309/E317 consume their JSR return address with PLA/PLA and indirect-jump through14/15, so inline words are barriers, not fallthrough code. Independently checked exact constant-BNE: physical1B71D LDA0F; three STA preserve Z;1B728 BNEB732 skips palette1B72A..1B73A. BF45 helper independently has coherent capped0360 state, signed world-coordinate subtraction,0372 acceleration and coordinate-helper tails; caller reachability remains unresolved. E0F6 timer dispatch X+=2/CPX0E and password CPY12 support finite table/destination domains. Fresh configured-binary decode audit of all proposed code ranges is running; no annotations yet. Residual-after-proposals recalculated5044 bytes/76 intervals (older redirect residual file predates final package). No gameplay replay, toolkit edits or cleanup.

Round02 batch accepted: +36801 bytes from independently reviewed package; current257116 classified/5044 unknown. 304 new annotations preserve earlier region content and Static/Observed distinction; map.validate passed, state saved/current map exported. Primary review and fresh exact decoding in round02/review-notes.md, fresh-decode-audit.json, independent-invariants.json, accepted-proposals.json. Residual bounded inspection now establishes additional indexed motion/pose arrays, password/PPU records, seven timer pointer words and coherent static coordinate/PPU/sprite/event routines. Corrected local splits:1E3F1..1E3F6 register-restoration code,1E3F6..1E3FA channel-mask data; IRQ vector at2000E namesDFAB, proving1DFBB RTI; E16B one-byte01 is pointed-to health decrement operand read throughC63C. LoneRTS1B2B0 has no established entry/ref and stays unresolved. Completing residual annotations with individual evidence, then fresh checkpoint pass-002.

## Round02 structural pass completed — checkpoint pass-002

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

**Incomplete:** actual classification is99.99961855355508%; rounded100.00% does not establish completion. Gain41844 bytes:25709 Code and16135 Data. Totals Code32805/Data98282/Image131072. Exact sole unknown physical[0x1B2B0,0x1B2B1), PRG13 CPU B2A0 under[12,13,14,15], byte60. Adjacent unreferenced RTS is insufficient alone to establish code; original purpose/data interpretation also unproven. Residual primary review accepted5043/5044 remaining bytes as coherent routines or consumer/pattern-backed storage, including IRQ-vector RTI and pointed-to health-delta byte; exact per-range contracts in round02/accepted-residual.json, fresh listings in round02/residual-code-decode.json. No accepted graph control reference enters the new data intervals. Earlier classifications, evidence, commentary and checkpoints preserved.

map.validate passed after both batches; analysis/state.json freshly saved and maps/current.json exported. Fresh checkpoint pass-002 validates/generates/rebuilds byte-identically, verification analysis/pass-002-verification.json; ROM SHA256 unchanged. Map SHA2561dc1705f060e9e44a159cbad4fdcf45df61dd01d3e09601c7937aae228f8af4c. Exact complement/per-bank counts in round02/counts.json; all banks fully classified except PRG13=8191classified/1unknown. No runtime replay this pass; reused durable natural stage0 and artificial stages2/4/6/terminal完 evidence. Toolkit NES-001 retained, no new issues or toolkit changes. Next full current-source commentary then redirect reasoning review of loneRTS. Detailed handoff disassembly-round-02.md follows; no archive/publish/cleanup/deletion.


## Round02 final exact classification / verification

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Incomplete: one unsupported byte remains despite rounding. Checkpoint pass-002 byte-identical; primary contracts and exact outcomes in disassembly-round-02.md, round02/review-notes.md and accepted-residual.json. R01-L001/L003/L004/L005 verified; R02-L001 ready. Earlier442 regions preserved exactly. No new runtime experiments or toolkit issues; existing toolkit-issues.md retained. Next current-source commentary then scoped redirect; writer finished.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 32 | 8160 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 32 | 8160 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 32 | 8160 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 32 | 8160 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 32 | 8160 | 0 |
| PRG 10 | 5342 | 2850 | 0 |
| PRG 11 | 7473 | 719 | 0 |
| PRG 12 | 959 | 7233 | 0 |
| PRG 13 | 5923 | 2268 | 1 |
| PRG 14 | 6425 | 1767 | 0 |
| PRG 15 | 6523 | 1669 | 0 |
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


Redirect round02 (pass-002): R02-L001 investigated with split/immediate producers, indirect consumer representations, stack contracts and independent neighbor boundaries. No proposal; exact sole residual [0x1B2B0,0x1B2B1), byte60, PRG13/$B2A0 under[12,13,14,15]. Primary/rejection review: redirect/r02-lone-return/rejection-review.md. Terminal candidate awaits coordinator primary-evidence inspection; no credible useful revised test identified. Map/state/ROM/source unchanged; current-source readability and byte-identical verification remain accepted. Existing NES-001 only, no new toolkit issue. Writer finished.

Final editorial acceptance (2026-12-02): source readability and editorial gate accepted, distinct from whole-ROM classification INCOMPLETE (262159/262160, sole[0x1B2B0,0x1B2B1)). Corrected eight obsolete continuation/exclusion comments plus title-stream pointer aliases; reused sound full-source reviews. Supported audit reconciled382 local fragment records referencing the preserved697 meaningful units;824 reviewed scaffold entries/1079 records. Fresh rebuild byte-identical and reading copy refreshed. See commentary/editorial-audit.md, commentary/audit.json and analysis/final-editorial-handoff.md. Existing NES-001 only; no new toolkit findings. No structural, ROM, toolkit, archive, publication or cleanup changes. Writer finished final editorial acceptance.

## Coordinator terminal handoff — justified incomplete, orchestration complete

Two sequential phase rounds finished; final acceptance worker completed targeted editorial fixes and supported audit. Coordinator inspected decisive rejection evidence and accepted terminal incomplete (coordinator/terminal-review.md), not blocked or whole-ROM complete. No useful supported revised method or ready lead remains on unchanged evidence.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

Exact residual physical[0x1B2B0,0x1B2B1),byte60; actual99.99961855355508%. Final checkpoint pass-002 unchanged, map/store valid, generated rebuild byte-identical. Current commentary audit passed824regions/1079records (697meaningful units+382fragment references), reading copy refreshed, no classified readability backlog. Final handoff final-handoff.md; archive-options/document-selection and coordinator/final-verification account for final preparation. Scenario ledger corrected to current successful stage4/ending recipes while preserving failures. No archive/publish/toolkit changes/deletion/cleanup. Remaining ambiguity is resumable if a concrete new producer/contract/format constraint appears; do not relaunch unchanged exhausted methods.


## User-authorized fallback disassembly round03

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This metric includes one explicitly user-directed Manual Data fallback; evidence-backed structural classification remains 262159 bytes plus one authorized ambiguous byte. This is mapping completion under the user's exception, not a newly proved structural role.

Before mutation, independently calculated the entire physical internal-map complement: exactly [111280,111281) = [0x1B2B0,0x1B2B1), length1, byte $60. The <=10-byte authorization condition passed; no other byte was annotated. Physical PRG13; CPU $B2A0 under effective banks [12,13,14,15]. User explicitly authorized generic Data, unknown meaning, Manual provenance for this residual. Supported map.annotate added region824, retaining all prior823 regions exactly. Comment/evidence explicitly distinguish user fallback from structural proof. Empty RTS versus adjacent resource constant remains unresolved; prior reference/consumer/neighbor/split-producer/stack investigation is reused in ../redirect/r02-lone-return/rejection-review.md and ../round02/unresolved-byte-review.md. No research reopened, no Observed/Static upgrade claimed.

Internal map validated, state saved, current map exported. Fresh checkpoint **pass-004-user-fallback** validates and rebuilds byte-identically; verification ../pass-004-user-fallback-verification.json, map ../../maps/pass-004-user-fallback.json, source ../../generated/pass-004-user-fallback. ROM SHA256 unchanged. Counts and every bank: counts.json; precondition pre-complement.json; successful API transcript rpc.json. Totals Code32805, Data98283, Image131072; only PRG13 changes to5923 Code/2269 Data/0 unknown. No execution run or coverage increment. Existing NES-001 only; no new toolkit issues (../toolkit-issues.md).

Technical attempt: generic shared protocol spelling was rejected transactionally before mutation; NES requires title-case enums and full region id. Before correction a checkpoint pass-003-fallback was inadvertently made from unchanged prior map; preserved as historical, byte-identical but NOT the accepted fallback checkpoint. pass-004-user-fallback supersedes it. No state corruption, ROM/toolkit changes, cleanup, archive, publication, commentary, or redirect performed.

Next sequential commentary worker must reconcile the new source/map and update the fallback byte's explanation, preserving prior commentary and evidence. Editorial acceptance and whole-project completion are not claimed by this disassembly pass. Historical terminal incomplete records remain preserved and superseded only as to map coverage by the explicit user exception.


| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 32 | 8160 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 32 | 8160 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 32 | 8160 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 32 | 8160 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 32 | 8160 | 0 |
| PRG 10 | 5342 | 2850 | 0 |
| PRG 11 | 7473 | 719 | 0 |
| PRG 12 | 959 | 7233 | 0 |
| PRG 13 | 5923 | 2269 | 0 |
| PRG 14 | 6425 | 1767 | 0 |
| PRG 15 | 6523 | 1669 | 0 |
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

## Final fallback editorial acceptance

Final current-source and editorial gate accepted after pass-004-user-fallback. Fresh supported commentary audit passed byte-identically and refreshed reading-after.asm: 824 reviewed regions,1079 reviewed unit records,editorial_audit=true. Exact reconciliation/hashes: analysis/fallback-round03/final-editorial-evidence.json; handoff: analysis/final-fallback-editorial-handoff.md. Corrected stale dependent fallback wording in source/review; no pending readability work or blockers. Coverage remains 262160/262160 only under the explicit one-byte Manual exception; structural role of physical111280 remains unresolved. No ROM/toolkit/map/state changes, research, archive, deletion or publication. No new toolkit issues; existing NES-001 retained. Coordinator selects final/archive-options documents separately.

## Coordinator final acceptance — explicit residual exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Coverage includes exactly one user-directed Manual generic Data fallback at [111280,111281); 262159 bytes retain evidence-backed structural classification. Its prior empty-RTS/resource ambiguity remains unresolved. Sequential fallback disassembly, full current-source commentary and separate final editorial review completed. Strict supported audit passed824regions/1079unit records with fresh byte-identical verification and current reading copy. Saved state/current map/accepted pass-004-user-fallback checkpoint and commentary frozen baselines match; independent store/map validation passed. Coordinator inspected final editorial evidence and ran verify-fallback-final.py successfully.

Current handoff final-handoff.md supersedes prior terminal-incomplete coverage only under the user exception; prior handoff retained at coordinator/prior-terminal-handoff.md. Archive contract inspected and archive-options.json refreshed:29 additional final documents selected,6 duplicate instruction scaffolding documents omitted,zero unaccounted Markdown. Final fallback authorization retained in fallback-round03/handoff.md. No open blocker or required work remains; no toolkit/ROM edits, archive, deletion, cleanup or publication. Final evidence coordinator/fallback-final-verification.json.
