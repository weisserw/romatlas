# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly underway

Baseline maps/baseline.json / generated/baseline rebuilt byte-identically (analysis/baseline-verification.json). Validated iNES mapper 1, 16 physical 8 KiB PRG banks and four 8 KiB CHR banks. Input unchanged. Game visually identified as Dr. Jekyll and Mr. Hyde. Exact reset/NMI/IRQ targets D066/D0FF/D257 inspected with effective banks [0,1,14,15].

Saved initial structural annotations to analysis/state.json: header 16, uniform FF PRG banks 0-3 32768, CHR image 32768, vector words 6 bytes. Initial contexts/candidates and review in analysis/round1. Normal title/start transition reached game field at frame1125; durable pre-field snapshot at frame1065. Broad progression ongoing. RPC helper race interrupted session; fixed local helper atomic request writes, restored saved snapshot and map; no toolkit change or toolkit bug claim. Old runtime evidence retained in rpc.jsonl and contexts-initial.json.

## Round 1 disassembly completed — incomplete

ROM classification: 72.41% (118647 / 163856 bytes classified; 45209 bytes unknown).

Header: 16/16 classified. Physical 8 KiB banks (file offsets include header):

| Section/bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 156 | 156 | 8036 |
| PRG 5 | 898 | 232 | 1130 | 7062 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 849 | 1163 | 2012 | 6180 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 247 | 0 | 247 | 7945 |
| PRG 13 | 929 | 0 | 929 | 7263 |
| PRG 14 | 4221 | 37 | 4258 | 3934 |
| PRG 15 | 3172 | 231 | 3403 | 4789 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Structural totals: 10316 code; 108331 non-code. All 237 regions have nonempty evidence annotations. This is separate from source readability: commentary has not yet run. Durable runtime evidence union: 4054 unique physical instruction starts / 8795 instruction bytes, including artificial scenarios; not whole-ROM execution coverage. Code classification includes statically inferred paths and does not claim each byte executed naturally.

Verified baseline and pass checkpoint: maps/baseline.json, generated/baseline, analysis/baseline-verification.json; maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json. map.validate and stock map validation passed; ca65/ld65 generated assembly rebuilt byte-identically; unchanged input SHA256 3e2872c000e97f052b3092e03be2071adca572173cbdc90f48dc9148f06f8450. Current internal state analysis/state.json; portable map maps/current.json. Only supported ROM-free map is a sharing deliverable; source/snapshots/evidence remain local.

Evidence and outcome: reset/NMI/IRQ vectors inspected, observed startup/title and park gameplay, supported RAM debug flag plus controller2 A/B used for later stage and Hyde. Cemetery stage5 and fence stage6 initialized with RAM1A/1B=5/5 and6/6, matching distinct frames. Hyde dark-world monster frame confirmed; exercised left+Up+B. Other short-pulse target experiments did not consistently initialize intended stages and are marked attempted. Ending shortcut from stage6 entered bank4 ending path; bounded delay-skip replay interrupted by server process termination before final frame. Ending/credits and boss remain unverified.

Data evidence: iNES header, declared CHR pattern storage; full FF banks0-3; visually repeated scene/tile index/attribute/pointer content banks6-9, planar graphics/palette content bank11 after practical inspection, plus eight exact uniform runs and14-byte debug sequence bounded by CPX0E consumer. Mixed-format banks use generic Data, not invented schemas. Classified from non-code content and exact boundaries, not lack of execution. Full code candidate graph anchored to contextual fetch roots; boundaries/decoded listing inspected, no overlapping instruction spans or KIL/unofficial/BRK anomalies.

Artifacts: round1/candidate-review-final.txt, candidates-final.json, contexts-initial.json, contexts-final.json, prg-pattern-review.txt, debug-flag-review.json, rpc.jsonl, metrics.json, unknown.json, uniform-classified.json. Reproducible routes and status in scenarios.json and gameplay.md. Earlier interrupted helper inspection remains preserved, superseded by candidate-review-complete/final. Local helper request race fixed atomically; server process exit143 during final replay is not identified as a toolkit defect.

Leads: no initial leads existed. R1-L1 title/debug contract verified; R1-L2 stage/form transitions partially verified (ending/boss deferred); R1-L3 bank-aware inline dispatch/connected handlers ready for redirect; R1-L4 audio interpreter/table/stream boundaries ready for redirect. Remaining mixed banks4/5/10/12-15 need supported static paths and bounded data review. Unknown complement exact in round1/unknown.json; no terminal exhaustion claim. Further natural play not required before investigating these concrete structural avenues.

Toolkit: no toolkit issues found; persistent report analysis/toolkit-issues.md.

## Round 1 commentary completed — current-source readability complete

Reviewed all 219 classified code slices (10,316 bytes), 18 non-code regions (108,331 bytes), and 147 unknown gaps (45,209 bytes). Entire current-source scope is readable, including older/unlabeled baseline code; no deferred readability ranges remain. commentary/review.json preserves all 384 scaffold ranges with reviewed summaries/source locations and 299 compact code units. commentary/source/game.asm and symbols.inc add descriptive routines/branches, hardware/RAM/OAM symbols and behavioral/format explanations. Unknown spans retain explicit physical-boundary/uncertainty notes; no structural annotations changed.

Fresh ca65/ld65 rebuild is byte-identical, recorded in commentary/verification.json and analysis/commentary-round1-verification.json; reading-after.asm refreshed. Frozen commentary before/, baseline.json and phase1-state.json retained; maps/current.json and analysis/state.json still match their frozen structural copies. Structural checkpoint remains maps/pass-001.json / generated/pass-001 / analysis/pass-001-verification.json. Commentary checkpoint is commentary/source/ plus review.json, verification.json and reading-after.asm. Whole-ROM classification remains 72.41%, incomplete. Final editorial audit remains pending by design.

Scope/interpretation details: commentary/progress.md and uncertainties.md; handoff analysis/handoff-commentary-round1.md. Existing redirect leads R1-L2/L3/L4 remain actionable; no terminal exhaustion claim. No toolkit issues found; analysis/toolkit-issues.md. No input/toolkit edits, archives, publishing or cleanup.

## Round 1 redirect active — round1-20261205-a

Started from completed commentary gate and maps/pass-001.json; 118647/163856 classified,45209 unknown, no structural edits. Research directory analysis/redirect/round1-20261205-a, resumable frontier.md. Reading full current-source dispatcher callers and audio graph; bounded terminal replay reuses exported stage6 state. A corrected static premise avoids assuming16 valid audio commands from AND0F: only12 words precede executable dispatcher at8151. Follow exact handlers and consumer-bound data before proposal. Input/toolkit unchanged; no new toolkit issues found.

## Round 1 redirect completed — combined ready batch, not terminal exhaustion

Research in analysis/redirect/round1-20261205-a followed113 queued handlers, recursive actor/phase/transition tables, selector2 scene vectors and selector5 NMI actor with explicit mapper contracts; audio53-header/86-stream grammar and residual graphics/sprite/parameter data investigated independently. No map/state annotations changed. Canonical proposal union24,315 code +20,858 data =45,173 unknown bytes, pending independent review; current accepted118,647/163,856 and unknown45,209 remain exact. If all proposals pass,36 ambiguous bytes remain across9 localized fragments. proposal-metrics.json and unknown-ledger.json preserve exact counts/banks/aliases/neighbors/dispositions; final-code-candidates.json and final-data-proposals.json are review recipes. Preparatory static helper contracts are separate from observed execution.

Ending wedding/terminal wait scene reached via artificial debug route, with exact inputs/delay edits and exported states. Final-stage Hyde initialized1A6/1B16 and controls exercised; world/scroll0160->0143 movement observed. Boss remains unverified because corresponding encounter-stream/progression relation and identity are missing after practical shortcuts; no arbitrary sweep or boss identity claim. scenarios.json updated. R1-L3/L4 improved and R1-L5/L6 ready; R1-L2 successful terminal outcome retained, boss continuation specifically blocked. No terminal exhaustion/rejection-review claim: next phase independently reviews combined batch.

Preservation-checks.json confirms original ROM hash, current map/state equality to frozen commentary and unchanged commentary verification. New confirmed toolkit documentation/API mismatch NES-001 (singular input form silently ineffective in NES); buttons-array workaround works and does not block. No toolkit/input changes, archive/publication/cleanup. Handoff analysis/handoff-redirect-round1.md; detailed results and frontier in attempt directory. Disk28GiB free; selected durable evidence retained.

## Round 2 disassembly active — independent review accepted, API annotation in progress

Input checkpoint maps/pass-001.json. Independent review accepts24,315 code +20,858 data bytes from ready R1-L3/L4/L5/L6; exact rationale and mechanical evidence analysis/round2/review.md, candidate-decode.json, helper-decode.json and mechanical-review.json. Expected final163,820 classified/36 unknown; these remain pending until saved validated map/checkpoint. API annotation batch uses configured release binary, map.load, Static provenance and explicit effective-bank CPU views. Existing state/map remain pass-001 until final batch save. Commentary/source and earlier records retained unchanged for migration. No toolkit/input changes. Resume active batch before any further phase; only after save run fresh pass-002 checkpoint then finalize metrics/lead/progress/handoff using round2/finalize.py. Broad progression and runtime evidence reused from redirect; boss spawn contract remains unresolved.

## Round 2 disassembly completed — incomplete

ROM classification: 99.98% (163820 / 163856 bytes classified; 36 bytes unknown).

Accepted24,315 new code +20,858 new data =45,173 bytes from independent review of the ready batch. Totals: 34631 code; 129189 non-code. All annotations evidence-backed; new provenance Static, with explicit CPU execution views for code. Prior classified regions and original ROM unchanged. Natural reachability and execution metrics remain separate; no runtime replay was required for unchanged saved evidence.

| Section/bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 1940 | 6252 | 8192 | 0 |
| PRG 5 | 2745 | 5447 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 1313 | 6860 | 8173 | 19 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 6801 | 1387 | 8188 | 4 |
| PRG 13 | 7428 | 764 | 8192 | 0 |
| PRG 14 | 7440 | 746 | 8186 | 6 |
| PRG 15 | 6964 | 1221 | 8185 | 7 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

R1-L3/L4/L5/L6 verified. Independent configured-binary decode checks10,768 exact instructions in230 groups, no overlap,305 supplemental reference operands re-resolved and22 helper ABI bodies inspected (447 incremental bytes). Dispatch stack/table/mapper contracts, complete audio grammar, bounded non-code patterns, graphic renderings and shared arithmetic/OAM continuations support acceptance. Full rationale round2/review.md; exact accepted-ranges.json, candidate-decode.json, helper-decode.json, mechanical-review.json. Nine exact residuals in round2/unknown.json and metrics.json preserve36 ambiguous bytes; no neighboring batch rejected.

Existing progression checklist reviewed: startup/park, later cemetery/final stage, Hyde/projectile, wedding/terminal ending visited; boss attempted. Reuse scenarios.json/gameplay.md and redirect runtime evidence. R1-L2 remains specifically blocked for missing boss encounter-stream/progression contract; no arbitrary RAM replay. This pass exhausts the ready structural batch without claiming terminal exhaustion. Next commentary migrates existing readable source across all current classification, then redirect reviews exact residuals with policy safeguards.

map.validate and checkpoint map validation passed; fresh maps/pass-002.json and generated/pass-002 rebuild byte-identically (analysis/pass-002-verification.json). analysis/state.json and maps/current.json saved. Existing commentary/source and historical files retained; no whole-current-source readability claim for new bytes until next commentary. ROM hash unchanged. No toolkit edits or new toolkit issues; confirmed nonblocking NES-001 remains in analysis/toolkit-issues.md with buttons-array workaround. No archive, publication or cleanup. Disk28GiB free at review; round2 durable selected evidence retained. Handoff: analysis/handoff-disassembly-round2.md.

## Round 2 commentary completed — current-source readability, not ROM completion

Preserved the entire prior commentary at analysis/round-2/commentary-round1-preserved, then prepared a fresh verified baseline. Carried valid review/names/comments by unchanged physical ranges. Read all10,768 new instructions and explained195 coherent code groups; reviewed all new bounded dispatch/audio/supplemental data and nine residual unknown notes. Full inventory11,149 entries/629 units reviewed with current source locations; no classified-source readability backlog. Concrete stale round1 gap claims and dependent routine prose corrected; shared OAM/actor/HUD fields named; CPU-paced delay wording clarified.

Source scope:34,631 code/129,189 non-code/36 unknown bytes; structural map/state unchanged at163,820/163,856 classified. Final fresh commentary/verification.json passes byte-identically; analysis/commentary-round2-verification.json retained and reading-after.asm refreshed. Readability/location/partition assessment and empty frontier in analysis/round-2/. Final editorial/archive audit remains pending. Handoff analysis/handoff-commentary-round2.md; commentary/uncertainties.md localizes residuals, actor/boss identity and missing encounter-stream contract. Redirect resumes exact residual questions; no terminal exhaustion claim. No new toolkit issues; existing nonblocking NES-001 remains. No toolkit/input edits, archive, publication or cleanup. Disk28GiB available.

## Redirect round 2

Current-source commentary gate complete. No classification changes: 163,820 / 163,856 accepted, 36 unknown bytes in nine spans. Corrected the prior world-only gameplay method by tracing the encounter-pointer writer and patching the supported coarse/tick cursor; initialized and exercised the major bank-4 actor in stage-6 alternate form. Boss identity remains unproved. Exact recipes and primary evidence: analysis/redirect/round2-20261205-a/source-route.json and moving/combat artifacts. Leads/scenarios updated with history preserved.

No ready classification proposals. Every residual received a localized code/data reasoning review against primary source/decodes, including mapper-helper resemblance and bank-context mismatch, independent NOP/data alternatives and exact boundaries. Exact map-derived complement: round2 attempt unknown-ledger.json. Coordinator rejection review required before accepting terminal incomplete: rejection-review.md. Compact handoff: analysis/handoff-redirect-round2.md. ROM/map/state/source/binary unchanged; preservation hashes verified. No active experiment or deferred promising test.

## Final editorial acceptance active

Coordinator accepted terminal incomplete after redirect round2 evidence/rejection review; no empty disassembly cycle. Targeted source corrections integrate the now-established stage6 encounter-cursor/world route to the visible large airborne bank4 actor, preserving uncertain boss identity/natural reachability. Current uncertainties physical typo corrected to1EDBE (CPUEDAE), historical records preserved. Concrete actor entry/field symbols improved. Final audit review/location contract prepared; running documented audit once ready. Source/review before edits preserved under analysis/final-editorial/. No map/input/toolkit/archive/cleanup changes.

## Final editorial acceptance completed — terminal structurally incomplete

Documented commentary.py audit passed once ready: byte_identical=true, reviewed_regions11149, reviewed_unit_fragments11202, editorial_audit=true; reading-after.asm refreshed. Compact meaningful inventory remains629 units in commentary/units.json. Exact source/field/route corrections and honest limits recorded in commentary/editorial-audit.md; no readability/editorial backlog remains. Audit/verification and assessment retained in analysis/final-editorial/, including pre-edit source/review. Map/state match frozen round2;163820/163856 classified,36 unknown unchanged. Handoff analysis/handoff-final-editorial.md. Coordinator handles archive options separately; no archive/cleanup/toolkit/input/map changes or extra agents. Existing nonblocking NES-001 only; no new toolkit issues found.

## Coordinator terminal handoff — orchestration finished; ROM incomplete

ROM classification: 99.98% (163820 / 163856 bytes classified; 36 bytes unknown).

Round2 redirect's terminal incomplete assessment was accepted after direct inspection of its localized rejection review, exact complement, physical decodes, byte comparison and decisive current-source excerpts under evidence-policy.md. Coordinator reasoning: analysis/coordinator-rejection-review.md. No ready classification lead or deferred productive experiment remains; new evidence or a justified corrected inference/method can reopen the preserved residual frontier. This is not whole-ROM completion. R1-L2 remains blocked on independent boss-identity evidence; its unresolved portion is preserved for resumption and is not reported as successful. No external blocker is being converted into orchestration success.

Final editorial audit passed byte-identically; all11149 review entries and11202 required unit/fragment records complete (629 meaningful units). Current source hashes and refreshed reading copy independently verified; frozen state/map match pass002. Fresh configured-binary store/map validations returned ok=true. Exact independent counts and verification: coordinator-structural-verification.json, coordinator-editorial-verification.json, coordinator-final-verification.json. Requirement audit: coordinator-completion-audit.md. Final handoff: terminal-handoff.md.

Inspected toolkit scripts/archive.py document-selection contract without calling archive(). archive-options.json explicitly selects18 additional final/history Markdown documents and omits only3 byte-identical generated instruction duplicates; automatic/default documents remain preserved as defined by the toolkit. All31 covered Markdown files accounted for with zero unrecognized files, verified in archive-document-selection-verification.json. No final result or handoff omitted. No archive execution, publication, cleanup, workspace deletion, toolkit edit or input change. Evidence/source/assets/checkpoints remain local. Existing nonblocking NES-001 only. Disk28GiB free. Coordinator workflow reached documented terminal incomplete handoff; structural classification remains honestly incomplete and resumable.
