# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly (active)

Baseline established once: `analysis/baseline-verification.json`, byte-identical true.
Game identified locally from credits and status strings as Ghostbusters II, Imagineering/Activision; mapper 1, 128 KiB PRG + 128 KiB CHR. Input hash unchanged.
Live server uses configured release binary via `run.py serve`; initialized map restored.
Initial startup reached 59 frames, effective slots [6,7,14,15], 441 fetched opcode addresses. Startup waits for 33 PPU vblanks (reset E1D1, loop E1E0). Initial 180-frame requests stopped at documented execution timeout with partial state retained; remaining scenarios are bounded 100-frame calls. Raw baseline is not classified. Discovery and classification checkpoint pending.
Live evidence/helpers: `analysis/round-001/`. Current experiment: startup, Start pulse/release, right+jump, right+fire+jump, then save natural snapshot. Next: vector/context discovery and inspect stage transition RAM for later-game shortcut.

Initial structural checkpoint `pass-001-initial` verified byte-identical: 161602 / 262160 classified (61.64%). Code1690, generic/header/vector Data28840, CHR Image131072. No instruction conflicts. Discovery artifacts `analysis/round-001/discovery-00.json` through `02`; accepted-candidates and coverage durable. Runtime title-delay attempt writing $0510=1 did not shorten wait; this was a mistaken operand interpretation and is rejected. New experiment restored clean `move-snapshot.json` before patching correctly decoded zero-page $05=0; no $0510 patch carries forward. Stage progression remains active, not exhausted.

Static continuation checkpoint `pass-001-static` verified byte-identical. ROM classification: 65.44% (171567 / 262160 bytes classified; 90593 bytes unknown). Code11655; Data28840; Image131072. Safe RAM-only store continuation proof and conservative callee-return summaries expanded graph by9965 bytes; no conflicts. Artifact `extended-discovery-*`, `safe-ram-continuations.json`, `safe-return-continuations.json`. Later-game artificial scenes now initializing; scene10 shows running gameplay and scene23 river/Statue system rendered after92 frames. Scene3 automatically moved to6 under held buttons; unsuitable as driving-gameplay proof. Remaining scene results pending.

## Round 1 — disassembly completed, incomplete ROM

ROM classification: 72.87% (191043 / 262160 bytes classified; 71117 bytes unknown).

Final checkpoint: `maps/pass-001-final.json`, `generated/pass-001-final/`, `analysis/pass-001-final-verification.json`; map validation and ca65 rebuild byte-identical. Header16 bytes classified Data. {'Data': 26744, 'Image': 144384, 'Code': 19915}. Exact per-bank metrics and unknown complement: `analysis/round-001/metrics.json`, `unknown-ranges.json`.

| Space/bank | Code | Data (incl. images) | Unknown |
|---|---:|---:|---:|
| PRG0 | 2198 | 74 | 5920 |
| PRG1 | 3181 | 1275 | 3736 |
| PRG2 | 3830 | 1074 | 3288 |
| PRG3 | 0 | 8186 | 6 |
| PRG4 | 1901 | 4 | 6287 |
| PRG5 | 1139 | 4790 | 2263 |
| PRG6 | 573 | 4 | 7615 |
| PRG7 | 1487 | 1892 | 4813 |
| PRG8 | 6 | 0 | 8186 |
| PRG9 | 6 | 82 | 8104 |
| PRG10 | 6 | 0 | 8186 |
| PRG11 | 0 | 6914 | 1278 |
| PRG12 | 6 | 8186 | 0 |
| PRG13 | 0 | 4915 | 3277 |
| PRG14 | 1919 | 0 | 6273 |
| PRG15 | 3663 | 2644 | 1885 |
| CHR0–15 (each) | 0 | 8192 | 0 |

Annotation evidence covers 191043 classified bytes (647 regions); semantic readability is the next commentary phase, not asserted complete. Durable runtime coverage: {'unique_rom_opcode_offsets': 4794, 'unique_rom_instruction_bytes': 11345, 'durable_natural_opcode_offsets': 0, 'durable_artificial_opcode_offsets': 4794} (opcode starts and instruction bytes separate from classification). Historical first server observed441 opcode starts at59frames before an external process exit; current durable coverage comes from later artificial scenario traces. Aggregate/detail budgets saved in `trace-*.json`; capacity0 deliberately drops details while preserving aggregates, aggregate_dropped=0 in retained summaries.

Progression: natural boot/title; verified artificial running10, driving12, Statue/river23, museum31, Vigo portrait40 and ending37. Final museum35 attempted and rendered; full combat trigger unresolved. Credits39 attempts ended with external exit143, not a toolkit defect; practical recipe retained. Rejected title wait patches0510/05 were restored away and did not establish progression. Static RAM-only successor roots and conservative call contracts grew code; a stricter audit separated ordinary RTS stack precondition from actual caller reachability. Final static expansion467bytes, closure reached; museum35 gave zero new fetched offsets.

Lead outcomes: D001/D003/D004 verified; D002 rejected, no unchanged retry. R001–R004 are redirect investigations with missing facts/recipes in leads.json. No prior ready leads existed. This is ordinary easy-gain handoff, not terminal research exhaustion. All classified boundaries/evidence retained; no unsupported unknown bytes promoted to data because unexecuted.

No toolkit issues found; `analysis/toolkit-issues.md`. External process143 interruptions and documented conservative bank propagation are limitations, not demonstrated toolkit bugs. No toolkit or ROM edits. Input SHA256 remains 84f7e9fa258e7bf123023c17187f26c24e8b512b68ddf8371e29e6f895f11bae. Free disk at handoff approximately22GiB; cited evidence retained. Compact handoff: `analysis/disassembly-round-001.md`.


## Round 1 — commentary current-source gate complete

All779 scaffold entries reviewed; all19,915classified code bytes plus every Data/Image/Unknown boundary has source explanations and consistent symbols. Covered car PRG0/1, river/Statue PRG2/3, foot/museum PRG4/5, menus/credits/presentation PRG6/7, remaining trampolines and the fixed-bank engine/audio/HUD/NMI. Cross-check against scenarios corrected initial scene-prefix naming before completion. Added scene-local RAM aliases, controller/request constants and purpose-specific branches.

Fresh source rebuild byte-identical; reading-after refreshed. Final source SHA2562113697b9b24668890adf024ec873be1b75935650821867c43d4798d4ce50221, symbols3ddec4478b798655eebd4dd2ce5aa19e6aa92d5029192f4944f0e01a46e7bd3e. Scope, final verification and compact handoff: analysis/commentary-round-001/. Full current-source readability complete; no deferred ranges. Final editorial_audit remains pending and was not run. Structural classification unchanged72.87%,71117bytesUnknown; existing redirect leads remain. No new toolkit issue; ROM/map/state/toolkit unchanged and all generated artifacts stay local.

## Redirect round 001 — active r001-a01

Checkpoint pass-001-final unchanged (state/map SHA256 6d60ea202081e1b95bd3af880687e3f77644af59b55309fadf86b47272b62eeb). Current-source commentary gate met. Research only, no classification edits.

- Read redirect and evidence policy; created exact 132-interval /71,117-byte complement at `analysis/redirect/r001-a01/unknown-complement.json`.
- R001: inspected car contact/projectile split pointers, river script/steering consumers, all nontrivial foot init/update handlers. Static graph produced3,625 candidate unknown bytes without existing-data conflicts.
- Expanded to independent presentation28-entry init/update dispatch, audio27-entry effect dispatch and6-entry pitch dispatch, text RTS-address dispatch. Current expanded graph proposes5,928 unknown code bytes; no data conflict. These remain research candidates pending independent disassembly review.
- Active frontier:53 conservative direct-call stops, chiefly known mapper control writes / balanced save/restore helpers; inspect actual contracts to avoid treating toolkit traversal limits as structural barriers. Connected presentation secondary dispatch and dense PRG resource/audio/graphics non-code blocks also remain in this same redirect. Evidence and scripts saved under `analysis/redirect/r001-a01/`.
- Disk22GiB available; no scratch bulk captures created. Representative progression and ending visited; credits external exit143 history preserved. Terminal assessment not made.

### Redirect r001-a01 — residual checkpoint

Research now resolves seven exact column containers and eight exact metasprite directories, audio preset/handler tables, DMC descriptor/sample bounds, and broad generic non-code metadata after consumer/boundary inspection. Raw proposal counts are13,161 unknown code bytes and55,266 non-code bytes, with zero mutual overlap; projected residual2,690 bytes/49 fragments. Accepted counts remain191,043 classified /71,117 unknown.

Current concrete work: a newly traced car group type21..2C split dispatcher resolves a275-byte body; compact residual helpers and presentation state machines are being inspected under static entry/return contracts. Presentation helper bank3:B431 executes two PLA instructions to unwind a caller, so it is not treated as returning to fallthrough. Stored continuations are separate structural-code claims with reachability unresolved.

Correction: progress subdispatch ADA5 has six words throughADB1, not seven. The apparent seventhAD60 crosses an RTS and LDA opcode; its two-byte unofficial decode at physicalED70 is excluded from code proposals and belongs to glyph lookup data. Historical raw discoveries remain intact. No map/source/ROM changes; no terminal assessment.

### Redirect r001-a01 — packaging combined batch

Substantive connected and independent investigation completed. Combined proposals cover71,113 current unknown bytes:15,238 Code and55,875 Data. None accepted during redirect. Exact projected remainder is four unreferenced RTS bytes in three physical intervals:42070+1,42761+2,115392+1. They remain ambiguous; no filler or no-op role is invented. Actual map still has132 unknown intervals totaling71,117 bytes.

`combined-code-candidates.json` plus `canonical-new-instructions.json` (6,608 compatible new instructions) preserve existing inventory and cover every proposed new code byte. Thirty-four alternative overlapping instruction views are explicitly retained for review in `instruction-alias-conflicts.json`; none leaves an uncovered proposed byte. False ED70 root is explicitly excluded, not canonicalized. `combined-data-proposals.json`, `data-evidence.md`, `return-contracts.md` and `residual-decodes.json` supply roles, boundaries and limits. Manual bounded routine slices decode exactly with no missing assembly or truncation.

Now writing persistent ready leads, exact-complement split dispositions and compact redirect handoff. No terminal incomplete/exhaustion assessment: ready proposals require independent disassembly. No runtime replay was needed for these static claims. Full current-source commentary must follow any accepted map changes; final editorial audit remains pending. Disk22GiB free, attempt141MiB, reusable scratch4KiB; no cleanup performed.

### Redirect round001 complete — ready for independent disassembly

Handoff `analysis/redirect-round-001.md`; attempt `analysis/redirect/r001-a01/result.md`. Ready IDs R001(13,159), R002(31,634), R003(24,241), R005(2,079) propose71,113 bytes total. R004 progression review preserved with an actual reduced-prospect reason; no repeated failed route. Every current unknown byte has a split disposition. Projected four-byte remainder remains unclassified and ambiguous.

Immutable ROM/map/state/source checks passed. Current map remains pass-001-final at72.87%; proposed counts are not accepted counts. Next independent disassembly review must assess the six-word progress correction, ED70 exclusion, bank/stack contracts, generic-data evidence and individual static helper claims. Then full current-source commentary is required. Redirect did not run final editorial audit or claim terminal exhaustion.

Read-only `python3 -S analysis/redirect/r001-a01/verify-proposals.py` passed: immutable hashes, exact complement, no code/data overlap, container/sprite constraints and6,608 canonical instruction lengths/views verified with the configured binary. Saved `mechanical-verification.json`; structural role review still required. Explicit command and proposal manifests added to compact handoff.

## Round 2 — disassembly complete, classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Accepted 71,113 previously unknown bytes (15,238 Code +55,875 Data); by kind now {'Data': 82619, 'Code': 35153, 'Image': 144384}. Exactly one pass from pass-001-final, baseline not repeated. Static provenance throughout new annotations; structural role and reachability kept separate. R001/R002/R003/R005 verified for 13,159/31,634/24,241/2,079 bytes. All previous647 regions retained byte-for-byte, including IDs and provenance; new206 regions, total853.

Independent review: [structural-review](round-002/structural-review.md), all6,608 fresh bank-aware decodes,34 BIT-skip alternatives, individual37 residual routine contracts,61 Data proposals. B431 unwinds stack; no returning fallthrough. Progress table ADA5 has six words; false ED70 unofficial decode excluded and glyph Data accepted. Seven column containers/eight sprite directories and audio/resource formats meet independent consumer/boundary constraints. Generic non-code does not claim complete original schema.

| Space/bank | Code | Data + Image | Unknown |
|---|---:|---:|---:|
| PRG0 | 4600 | 3592 | 0 |
| PRG1 | 6179 | 2013 | 0 |
| PRG2 | 5733 | 2459 | 0 |
| PRG3 | 0 | 8192 | 0 |
| PRG4 | 2017 | 6175 | 0 |
| PRG5 | 3201 | 4988 | 3 |
| PRG6 | 2951 | 5241 | 0 |
| PRG7 | 3914 | 4278 | 0 |
| PRG8 | 6 | 8186 | 0 |
| PRG9 | 6 | 8186 | 0 |
| PRG10 | 6 | 8186 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 6 | 8186 | 0 |
| PRG13 | 0 | 8192 | 0 |
| PRG14 | 2311 | 5880 | 1 |
| PRG15 | 4223 | 3969 | 0 |
| CHR0–15 (each) | 0 | 8192 | 0 |

Header16 classified Data. Exact metrics/complement: round-002/metrics.json and round-002/unknown-ranges.json, computed from internal analysis/state.json. Four unknown RTS bytes at physical42070+1 (PRG5:A446),42761+2 (PRG5:A6F9),115392+1 (PRG14:C2B0). Lack of an independent code/data anchor retains ambiguity, while neighboring selected RTS handlers are Code. Rounded100.00% is incomplete. Primary remaining review: redirect/r001-a01/unproposed-four-bytes.json; no terminal exhaustion asserted by this phase.

Checkpoint pass-002-final: map validation ok; ca65 generation/rebuild byte-identical; analysis/pass-002-final-verification.json. State/current/checkpoint SHA256 eb3fb20b6571114fea60ebe1d2c1ea7ad48366a3caed1e8e71d050f128d72267. Frequent durable intermediate map saves completed. ROM hash unchanged; no toolkit/ROM edits, publication or cleanup.

Before acceptance preserved entire prior commentary at [prior-commentary-pass-001-final](round-002/prior-commentary-pass-001-final/) with round-002/prior-commentary-manifest.json. Existing maintained commentary/source unchanged and still refers to prior map. Full current-source commentary must now carry forward valid physical/dependency names/prose and cover every new region; editorial audit/final completion gates remain pending.

Scenarios/progression evidence reused: representative running/driving/river/museum mechanics and ending37. No new runtime experiment: no changed structural question justified unchanged replay. Full Vigo combat/natural credits unclaimed; documented external143 credits attempts retained. No toolkit issues found; [report](toolkit-issues.md). Compact handoff: [disassembly-round-002](disassembly-round-002.md).

Commentary round002 active: fresh baseline prepared after verified preservation of all26 prior tree files; original current tree also moved intact to analysis/round-002/original-commentary-pass-001-final. Carried647 unchanged classified blocks by exact physical identity, byte-identical carry verification passed. First36 new car code blocks semantically reviewed; pending scope and integration frontier retained in commentary/progress.md and analysis/commentary-round-002/pending.json. No successful commentary handoff yet.

Commentary round002 completed current-source readability against pass-002-final. All856entries /845units reviewed;647 unchanged classified blocks preserved/carried and145new Code +61new Data blocks fully reviewed. Three residual Unknown intervals retain honest RTS ambiguity notes. Scene-local/shared symbols, caller/data dependencies,34BIT-skip views, six-word ADA5, ED70glyph Data and B431 stack unwind reconciled. Fresh supported verify byte-identical; reading-after refreshed. Exact scope/hashes and compact handoff: analysis/commentary-round-002/scope.json, final-verification.json and analysis/commentary-round-002.md. No readability ranges deferred. Final editorial audit pending, not run; whole-ROM classification remains262156/262160 (four Unknown bytes). No toolkit/ROM modifications, cleanup/deletion, archive or publication; disk22GiB free.

## Coordinator terminal research decision

Inspected round002 rejection reasoning and decisive primary artifacts; accepted terminal-incomplete research handoff with four Unknown bytes. No credible corrected inference/test remains under current evidence; no empty workflow cycle requested. See analysis/coordinator-rejection-review.md. This is not ROM classification completion. Final editorial acceptance, fresh verification and archive-options accounting remain pending.


## Final editorial acceptance

Targeted final review accepted using retained856-entry/845-unit readability credit. Corrected three stale continuation/classification comments and inventory summaries; refined two control aliases and seven scene-table operands with explicit CPU aliases. Supported commentary.py audit passed with fresh byte-identical rebuild and refreshed reading copy. See [final editorial handoff](final-editorial-handoff.md) for current identities, scope and limitations. Classification remains incomplete at262156/262160 with four Unknown bytes; no research/classification, archive/cleanup/publication or goal completion performed.

## Terminal handoff — orchestration preparation complete, ROM incomplete

Sequential rounds001/002 and targeted final editorial acceptance finished. Coordinator accepted localized terminal-incomplete research only after inspecting rejection reasoning and decisive primary artifacts. ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown). Rounded percentage does not establish completion. Final structural checkpoint pass-002-final remains unchanged; fresh source audit856entries/845units passed byte-identically and refreshed the reading copy. No current-source readability range remains deferred.

Terminal conclusions and exact residuals: analysis/terminal-handoff.md. Final source identities: analysis/final-editorial-handoff.md. R006 remains resumable with evidence-based reopening conditions; it is not completed classification. No active productive investigation or unconsumed ready lead remains.

Inspected toolkit scripts/archive.py document-selection contract. archive-options.json selects22 additional final/history documents and omits six duplicate historical preparation instructions; zero unrecognized Markdown is unaccounted. See analysis/archive-document-selection.md and archive-document-selection-check.json. Final read-only requirement checks are recorded in analysis/completion-audit.json by verify-terminal.py. This prepares archive review; no archive execution, cleanup/deletion, toolkit/ROM edit or publication occurred.

## Explicit user-directed Manual fallback disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized a batch exception: if the verified residual complement was at most 10 bytes, classify it as generic Data with unknown meaning and Manual provenance, without redirect research. Before any mutation the exact complement was verified as four bytes in three intervals: physical 42070+1 (PRG5:$A446, effective [4,5,14,15]); 42761+2 (PRG5:$A6F9..$A6FA, same context); 115392+1 (PRG14:$C2B0, effective [unknown,unknown,14,15]). Physical offsets include the 16-byte iNES header. These are stored Data with no execution views or invented semantic labels.

This is a user-directed fallback, not a new structural proof. Prior ambiguity between standalone RTS/no-op code and residue remains unresolved, and meaning is unknown. Existing reference/consumer/boundary investigation is retained in redirect/r002-a01/rejection-review.md, redirect/r001-a01/unproposed-four-bytes.json and terminal-handoff.md. No Static or Observed role, fill purpose, table extent, unused status, natural entry or execution is claimed. Confidence 1 records certainty of the requested Manual assignment only. The remaining 262156 bytes retain their prior evidence-backed annotations.

Supported configured-binary api.describe/map.load/map.annotate/map.validate/map.save/map.export calls accepted three new Manual Data regions. All 853 prior regions are unchanged, for 856 total. Internal kinds: Code 35153, Data 82623, Image 144384. Every PRG/CHR 8 KiB bank now has 8192 classified bytes and zero unknown; header16 remains Data. Exact per-bank counts: fallback-disassembly/metrics.json. Only PRG5 Data changed by +3 to4991 and PRG14 Data by +1 to5881; code/image counts unchanged. Runtime coverage/scenarios unchanged; no new execution experiment or redirect was performed.

Fresh checkpoint pass-003-manual-fallback validated and rebuilt byte-identically: ../maps/pass-003-manual-fallback.json, ../generated/pass-003-manual-fallback/, pass-003-manual-fallback-verification.json. State/current/checkpoint map SHA256 bee0fced368927799e3622bba3174135207825853ccbd2f899aba1682b27942e. ROM SHA256 remains84f7e9fa258e7bf123023c17187f26c24e8b512b68ddf8371e29e6f895f11bae. Full Manual-assignment coverage under the explicit exception is complete; independent structural proof of these four bytes remains unresolved. Current-source commentary and final editorial acceptance against this changed map remain pending.

The entire current commentary tree is preserved byte-for-byte at fallback-disassembly/prior-commentary-pass-002-final; the active commentary tree was left unchanged. Hash manifest and pre-mutation complement: fallback-disassembly/before.json. API/annotation/validation records and bounded apply script are in the same directory. Next commentary must carry forward existing names/prose by physical identity and update the three former Unknown boundary comments to honestly describe Manual generic Data and retained ambiguity. Do not claim new evidence or do residual redirect research.

No toolkit issues found; toolkit-issues.md retained. No ROM/toolkit edits, deletion, archive or publication. Disk22GiB free; no bulk captures or scratch cleanup. Historical terminal/research records remain unchanged and are superseded only as to current map coverage by this explicitly authorized exception.

## User-directed Manual fallback commentary and editorial acceptance

All 262160 assigned bytes are readable;856 regions/845 units reviewed, no deferred source. Fresh supported preparation reconciled frozen map/state with pass-003-manual-fallback; prior active tree preserved at fallback-commentary-prior-active. Three Manual Data spans explicitly retain unknown meaning and RTS/residue ambiguity; no independent structural proof is claimed. Corrected three additional stale continuation/classification claims. Supported strict audit passed with fresh byte-identical verify and refreshed reading copy. Scope/hashes: [fallback-commentary.md](fallback-commentary.md), [fallback-commentary-hashes.json](fallback-commentary-hashes.json); current [final editorial handoff](final-editorial-handoff.md). No toolkit issues found. No research, ROM/toolkit edits, cleanup/deletion, archive/publication or completion action performed.

## Coordinator final acceptance — explicit Manual exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Of these262156 retain evidence-backed classification; four are solely user-directed Manual generic Data at42070+1,42761+2,115392+1. Meaning and prior code-versus-data ambiguity remain unresolved. No residual redirect research occurred. R006 remains blocked as an independent structural-proof question.

Separate sequential fallback disassembly and commentary workers completed. Coordinator inspected exact prior complement, annotation provenance, preservation of all853 prior regions, checkpoint/current/frozen-map identity, updated source explanations, review inventory and final editorial scope. Re-ran supported strict commentary.py audit after worker handoff:856 regions/845 units, editorial_audit=true, byte_identical=true; reading copy matches source. Fresh pass-003-manual-fallback verification passes; ROM unchanged. No toolkit issues found.

Inspected archive.py document contract; archive-options.json selects31 additional final/history Markdown documents and omits12 duplicate preparation instruction documents, with zero unaccounted Markdown. Final fallback and prior terminal conclusions are retained. Final requirement-by-requirement checks: verify-fallback-terminal.py and completion-audit.json. No archive, deletion/cleanup, publication or toolkit edit performed. Terminal conclusions: terminal-handoff.md; commentary scope: fallback-commentary.md. All requested orchestration/preparation gates pass under the explicit user exception; no independent structural proof or full gameplay/hardware compatibility is claimed for unresolved matters.
