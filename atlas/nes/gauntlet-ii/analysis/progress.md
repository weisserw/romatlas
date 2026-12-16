# ROM analysis progress

Round 2; current phase: terminal handoff complete (justified incomplete ROM). Final editorial acceptance and document accounting passed; no active phase. Prior round history preserved below.
Verified baseline: maps/baseline.json, generated/baseline, analysis/baseline-verification.json; byte-identical SHA256 4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b. Baseline is raw export, not classification.
ROM: 262160 bytes, mapper 4, 16 physical 8 KiB PRG banks, 131072 CHR bytes. Reset vector $F6C2 maps physical 0x1F6D2 at initial [0,1,14,15]; title visually identifies Gauntlet II.
Bounded startup tracing recorded 143 frames; detailed capture reduced to capacity zero after initial 23 frames. Gameplay and static candidate review ongoing.

Interim: classification 241203/262160 (92.0060268538%); 20957 unknown. Verified checkpoint maps/round01-disassembly-a.json / generated/round01-disassembly-a / analysis/round01-disassembly-a-verification.json. Packed speech directory and payload banks0–12 supported by nibble DAC consumer (analysis/round01/dac-decode.json) and bank-quarter inspection (packed-data-inspection.json). Natural level1 Warrior, movement/shot/magic routes complete through frame823. Later-stage RAM experiments: $46/$52 corroborated but direct PC lacked return contract; $16/$17 did not transition; NMI callback overwrite repeatedly restarted loader (level counter changed37; black frame). These recipes rejected; investigating correct one-shot stage entry and preserving exact failures. Persistent server tool session ended; workaround is bounded self-contained server batches restoring durable gameplay.snapshot. No toolkit edits.


## Round 1 disassembly final

ROM classification: 93.60% (245378 / 262160 bytes classified; 16782 bytes unknown).

Incomplete. Current checkpoint: maps/round01-disassembly-c.json, generated/round01-disassembly-c, analysis/round01-disassembly-c-verification.json. map.validate passed; generation and fresh assembly verification byte-identical. Input SHA256 unchanged. Earlier checkpoints a/b preserved. Map SHA256 4bd6405a0a601c2a3c7d0f8e9c44b5442662ae2460a1a540714682465bb8a31c.

| PRG bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 2235 | 0 | 2235 | 5957 |
| 14 | 2220 | 0 | 2220 | 5972 |
| 15 | 3333 | 6 | 3339 | 4853 |

Header16 Data; each CHR bank0–15 has8192 Image bytes classified and0 unknown (131072 total). Unique classification totals: {"Code": 7788, "Data": 106518, "Image": 131072, "Text": 0, "Padding": 0, "Unknown": 0}. All regions have evidence annotations; full routine/variable readability is pending commentary. Execution coverage is separate: natural startup+level1 trace recorded4060 unique instruction starts /6295 contexts, zero aggregate drops; detail discarded intentionally, not execution loss. See gameplay-trace.json. Later artificial traces are separate, never natural reachability.

Static code batches:3613 startup-connected bytes,2169 additional connected gameplay slices,2006 level-initializer/scheduler slices. Candidates checked with explicit CPU slots, no overlapping instruction conflicts, no KIL/BRK/unofficial anomalies in final review. Data barriers preserved. No claims of full hardware/game compatibility.

Progression contract research produced useful scheduler understanding: FD99/FE45 consumes inline task entry; FDED stores exact next PC into0544/0574 indexed task slots. Corrected task0 entry=C238 (not C237), delay05D4=0. RAM46 selects map,52/53 display level. Corrected stage20 test changed display20 and map output; subsequent combat and later100 experiment recorded separately. Failed earlier approaches remain preserved in investigation/scenarios.

Stop single disassembly pass at this supported batch; remaining unknowns PRG13–15 need focused inline-text/table/control-flow investigation. Ready leads in leads.json preserve exact continuation; redirect must assess remaining progression and code/data consumers, not repeat rejected contracts unchanged.

Toolkit report: [analysis/toolkit-issues.md](toolkit-issues.md): no toolkit issues found. Persistent tool-host session termination worked around with fresh bounded servers and durable snapshot import; no toolkit change or compatibility claim. Disk/scratch checked at final handoff, ample space; durable snapshots/captures stay local.

Current phase: round1 disassembly complete, incomplete ROM; ready for commentary. Corrected task shortcut confirmed different level20 map plus active combat. Far selector100/display99 produced distinct magenta map with player/projectile after30+12f; visible LEVEL99, so logical level100 not claimed. Detailed routes and unsuccessful alternatives in scenarios.json; no natural later-level reachability claim. Newly collected later scenarios are concrete replay leads, not classified solely from selectors. Full evidence-backed classification remains93.60%; no terminal exhaustion claim.

## Round 1 commentary complete

Full current-source readability reviewed across all 465 physical entries; all classified code/data/images and unknown boundary notes covered. See analysis/handoff-round01-commentary.md and commentary/progress.md. Fresh final commentary verification passed byte identity and reading-after.asm refreshed. Classification unchanged at 93.60%; 16782 unknown. Final editorial acceptance remains pending. No toolkit issues found.

## Round 1 redirect in progress — r01-20261213-structural

Input round01-disassembly-c, map SHA256 4bd6405a0a601c2a3c7d0f8e9c44b5442662ae2460a1a540714682465bb8a31c. Current-source commentary gate complete. Research only; classification unchanged 245378/262160 (93.60%), 16782 unknown in 146 exact intervals. Attempt directory analysis/redirect/r01-20261213-structural holds exact ledger, known-code decode, inline-consumer and connected static graph work. Initial graph supports a substantial batch but is provisional: additional inline palette and attribute-rectangle contracts must be installed before reviewing code candidates, to exclude payload decoding. Stage shuffle initializer A4E4/A508 recovered: identity requests 1..117, swap entries102/105, shuffle6..102 and105..115. Productive frontier: validate inline FBAD pointer consumer, finish graph/code/data boundary review, follow table references independently, then bounded later snapshot replay and targeted progression. Not exhausted; next phase must not start yet.

Redirect structural investigation update: validated all known inline stack contracts (text, palette, task/callback, map iterator, title attributes and attribute rectangles). Direct+consumer-backed indirect graph currently ~8.8KiB new static code and547 inline bytes, with no invalid opcode barriers; final independent boundary review pending. Consumer-controlled dispatch seeds recorded, including object types9..21 and tile actions. Copy contracts establish8*375+8*95=3760 bytes of tile definitions. `stage-record-decoding.json` matches116 successive directory endpoints and all117 1024-cell maps; CHR directory/map physical229392..261663 is data inside previously blanket Image classification (correction, no net addition).

Corrected progression recipe patches RAM73 active-player request, not just46: request62 maps through saved permutation to record7, executes paired actor type18 atD236 (candidate dragon; visual identity still uncertain). Supported position shortcut and combat recorded; health changes observed. Request105 treasure and116 secret experiments now running from clean snapshot with proper task0 continuationC238. Exact recipes/captures/traces in attempt directory. Remaining immediate work: finish reserved-state observations, review data roles vs generic fallback and exact proposal counts/overlaps, document isolated routines with explicit static contracts, persist combined leads and handoff. Classification/source remain untouched.

## Round 1 redirect complete — combined ready batch

Output handoff analysis/handoff-round01-redirect.md. Completed unique attempt analysis/redirect/r01-20261213-structural/ preserved. Ready IDs: R01-STAGE-CONTRACT,R01-GAMEPLAY-CODE,R01-PRG13-15-DATA,R01-CHR-STAGE-CONTAINER; new blocked low-priority R01-AMBIGUOUS-RETURN-STUBS. Input/output accepted checkpoint unchanged round01-disassembly-c; map/state SHA4bd6405a0a601c2a3c7d0f8e9c44b5442662ae2460a1a540714682465bb8a31c, sourceSHAb0c76b16a111f0852a024ebd080317fa41b6c8acf578827cd2c609cdff21aa1a, ROM unchanged. Fresh configured release map.validate passed; prior source and checkpoint byte-identity verification remains applicable to unchanged files. Classification93.60%,245378 accepted,16782 unknown. Proposed additions16778=8855Code+547inline+7376Data; hypothetical residual4 only after independent acceptance. No map/source annotations in redirect. CHR32768 retyping is separate zero-net correction, not new classified bytes.

Connected/direct+dispatcher graph and independent inline/data/copy-count/CHR record/normalization/progression avenues investigated coherently; helper entries independently checked via meaningful stack/data/control contracts, entry-byte corrections documented. Four residual bytes retain localized ambiguity rather than a missing-caller prerequisite for all routines. Grounded paired-actor attempt, timed treasure mechanic and secret reserved map recorded; exact snapshot/patch/input/budget recipes and negative interpretation corrections preserved. Ready for one combined independent disassembly review, not terminal exhaustion and not an empty cycle. Final editorial audit still pending. No toolkit issues found; no toolkit edits, archive, publish or deletion. Disk24GiB free/scratch160KiB/attempt40MiB.

## Round 2 disassembly complete — incomplete ROM

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Independent review accepted16778 new bytes:8855 Code,547 inline Text/Data,7376 other Data; also corrected32768 existing CHR Image bytes to Data, zero net gain. See [review](round02/review.md), fresh [mechanical checks](round02/independent-check.json), [consumer decodes](round02/contract-review.txt), independent [container extents](round02/container-check.json). All275 proposals accepted only after role/contract/physical-boundary inspection. Structural Code remains Static; no natural reachability inferred from selector pointers, artificial RAM or legal decoding alone.

Checkpoint [round02-disassembly-b](round02-disassembly-b-verification.json): map.validate passed; configured release generated fresh source and verification returned ok=true,byte_identical=true. Map SHA256 `748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99`. Input SHA256 unchanged `4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b`. Internal state/export saved;278 annotation results plus preserved image-region edit. Round02-disassembly-a is an unchanged-input checkpoint produced after a rejected annotation attempt; preserved for history and not the final result. Missing id/duplicate label attempts were rejected without saved state change; create usesid0 and split labels use unique physical-offset suffixes. No toolkit defect inferred.

| Space/bank | Code | Data incl. Text | Image | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| PRG0 | 0 | 8192 | 0 | 8192 | 0 |
| PRG1 | 0 | 8192 | 0 | 8192 | 0 |
| PRG2 | 0 | 8192 | 0 | 8192 | 0 |
| PRG3 | 0 | 8192 | 0 | 8192 | 0 |
| PRG4 | 0 | 8192 | 0 | 8192 | 0 |
| PRG5 | 0 | 8192 | 0 | 8192 | 0 |
| PRG6 | 0 | 8192 | 0 | 8192 | 0 |
| PRG7 | 0 | 8192 | 0 | 8192 | 0 |
| PRG8 | 0 | 8192 | 0 | 8192 | 0 |
| PRG9 | 0 | 8192 | 0 | 8192 | 0 |
| PRG10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 | 8192 | 0 |
| PRG12 | 0 | 8192 | 0 | 8192 | 0 |
| PRG13 | 2661 | 5531 | 0 | 8192 | 0 |
| PRG14 | 6330 | 1859 | 0 | 8189 | 3 |
| PRG15 | 7652 | 539 | 0 | 8191 | 1 |
| CHR0 | 0 | 0 | 8192 | 8192 | 0 |
| CHR1 | 0 | 0 | 8192 | 8192 | 0 |
| CHR2 | 0 | 0 | 8192 | 8192 | 0 |
| CHR3 | 0 | 0 | 8192 | 8192 | 0 |
| CHR4 | 0 | 0 | 8192 | 8192 | 0 |
| CHR5 | 0 | 0 | 8192 | 8192 | 0 |
| CHR6 | 0 | 0 | 8192 | 8192 | 0 |
| CHR7 | 0 | 0 | 8192 | 8192 | 0 |
| CHR8 | 0 | 0 | 8192 | 8192 | 0 |
| CHR9 | 0 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 | 8192 | 0 |

Header16 Data. Exact role totals `{"Data": 146799, "Image": 98304, "Code": 16643, "Text": 410}`. 597/597 regions have evidence. Counts treat Text as Data in bank table. Explicit Unknown and raw export gaps count0 classified.

Residuals: physical122429..122431 (bank14 CPUDE2D..DE2F,A61660) and128836 (bank15 CPUF734,60). Reviewed localized alternative interpretations in review.md: tiny complete restore/return and return stubs lack incoming contract or comparable discriminating semantics; neither presumed Code nor presumed Data. No forcing completion. This is a one-pass easy-gain stop and handoff to commentary/redirect, not terminal exhaustion.

Saved natural level1 and artificial paired-actor/treasure/secret evidence reused; no unchanged replay. Full progression checklist retained in scenarios.json. Source of corrected semantics: redirect findings/reserved-results, actual requests73..76 and6402 permutation; gameplay.md now explicitly withdraws earlier46-only logical stage identities while retaining captures. Ending remains unobserved; ordinary progression wraps requests>=103 to6, reserved rooms separate. No new runtime coverage claimed. Prior natural execution4060 unique instruction starts/6295 contexts remains separate from artificial observations; full current-source readability and final editorial gates pending after newly generated source. Prior commentary untouched.

Lead outcomes: R01-STAGE-CONTRACT verified (correct request/scheduler contract); R01-GAMEPLAY-CODE verified (static combined paths); R01-PRG13-15-DATA verified; R01-CHR-STAGE-CONTAINER verified (retyped). R01-AMBIGUOUS-RETURN-STUBS remains blocked pending independent entry/role evidence, not a universal live-caller prerequisite. No other actionable connected continuation remains outside classified batch; redirect can assess residual reasoning without unchanged arbitrary-PC experiments.

Toolkit report: [toolkit-issues.md](toolkit-issues.md): no toolkit issues found. Disk24GiB free; scratch160KiB. All source, captures and state local. No toolkit modification, publication, archive or deletion.

## Round 2 commentary active

Prior commentary preserved in full under round-2/commentary. Fresh baseline prepared against round02-disassembly-b, 599 scaffold entries. Exact physical/type matches carried for 319 entries; fresh carry verification byte-identical. All 167 new Code fragments inspected and purpose notes drafted; applying source names/internal entry descriptions and reviewing changed data, CHR container and request/permutation dependencies. Current-source readability is in progress; final editorial acceptance remains reserved for after redirect. Map/state/ROM unchanged by commentary.

## Round 2 commentary complete — redirect next

Current-source readability complete: 599/599 scaffold entries and 322 meaningful units reviewed across 16643 Code/146799 Data/410 Text/98304 Image; all 167 new code fragments and changed data described. Prior full commentary preserved under round-2/commentary, 319 valid exact physical/type regions carried and reverified. Corrected CHR-stage role and request/permutation/display dependencies; no classified readability backlog. Four unknown bytes remain explained and unclassified. Fresh final rebuild byte-identical, source SHA256 3584b7f2988c06839ac79e8f8a6fe4e08ea97583a69a6ca6149556c4e1998b90; reading copy refreshed. See handoff-round02-commentary.md. Map/state/ROM unchanged. Final editorial acceptance audit remains pending after redirect; not run here.

## Round 2 redirect complete — incomplete, coordinator rejection inspection pending

Unique attempt r02-20261213-contract-review reviewed current-source handoff, exact map complement, source/uncertainty/lead families and primary prior evidence. No map/state/source/ROM changes. Checkpoint round02-disassembly-b SHA748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99 unchanged.262156/262160 classified (99.9984742142%),4 unknown: physical122429..122431 PRG14 DE2D A61660 and128836 PRG15 F73460. Proposed0/accepted0. Full current readability complete; final editorial gate pending.

Combined I/O/stack and renderer/reset exit topology with same-ROM idiom controls, literal target/return-word checks and localized prefix/return alternatives. DE2D idiom has22 accepted counterparts but no independent downstream contract; renderer exits bypass it. Sole rawDE2D word is packed speech; no target proof. F734 no-op return has no comparable discriminating semantics. Neither permits generic Data based on absence of execution. Reviewed broad progression correction and wrapped ordinary requests; no supported terminal shortcut or residual-linked gameplay test remains. No unchanged replay or arbitraryPC execution.

Persistent leads pass appended, R01-AMBIGUOUS-RETURN-STUBS history updated, no ready lead. Compact claim-by-claim rejection review with primary artifacts: analysis/redirect/r02-20261213-contract-review/rejection-review.md. Coordinator MUST inspect reasoning before terminal incomplete; frontier contains no productive revised test, not interrupted research. Handoff analysis/handoff-round02-redirect.md. No toolkit issues found; no toolkit edits,archive,publish,delete. Disk24GiB free/scratch160KiB.

## Coordinator terminal handoff

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Orchestration reached justified terminal incomplete after coordinator inspection of round2 rejection review and its primary artifacts, a clarification about orphaned Code versus non-code residue, and the A623 comparison. No new ready lead or useful revised test remains. Unknown ranges remain physical122429..122431 (bank14 DE2D..DE2F) and128836 (bank15 F734). Do not mark ROM classification complete. No phase is blocked or pending; future reopening conditions are in coordinator-rejection-review.md and leads.json.

Final editorial acceptance passed after fixing16 player-request operand names,217 missing Code-fragment unit records and18 stale review summaries. All599 scaffold entries/539 unit records reviewed; no readability backlog. Fresh commentary audit returnedok=true,byte_identical=true,editorial_audit=true and refreshed reading-after.asm. Final source SHA2564f2182b9a8fcb572122a32cecafc6200f3458f9c660fba625005a7ef845e987d. Current checkpoint round02-disassembly-b, map/state SHA256748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99; configured map/store validation passed. Input SHA256 unchanged.

Terminal handoff: terminal-handoff.md; requirement audit: completion-audit.md; exact fresh complement/identities: current-audit.json. Toolkit issues: no toolkit issues found. Natural/artificial coverage, ending unobserved and remaining semantic uncertainty are reported separately.

Inspected toolkit scripts/archive.py document-selection contract. Root archive-options.json includes documents/omitted_documents arrays; archive-document-accounting.md and archive-document-verification.json account for every31 Markdown files under analysis/commentary, including ignored subdirectories. Selected18 additional final documents; omitted3 duplicate historical instruction copies only; no unrecognized files. Final results/rejection reviews/handoffs preserved. No archive, publication, toolkit edit, workspace deletion or cleanup executed. ROM, internal evidence, restored source and assets remain local.

## Explicit residual fallback disassembly complete — commentary next

User-authorized batch exception conveyed by coordinator: ONLY <=10 residual physical bytes may be generic Data with Manual provenance, unknown meaning and no evidence-backed structural claim. Independently recomputed exact complement from current state before mutation: physical122429 length3 and128836 length1, total4. Input checkpoint round02-disassembly-b, SHA748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99. Supported map.annotate applied only these two intervals, then map.validate/map.save/map.export succeeded. All597 prior regions exactly unchanged.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Count includes4 explicitly authorized Manual fallback bytes; evidence-backed structural count remains262156 (99.9984742142%). Prior ambiguity persists: DE2D restore/return pattern lacks occurrence-specific discriminating contract; F734 bare return versus residue remains unresolved. Earlier searches, consumer/nearby-code review and rejection history remain preserved by reference; no proof of Data, dead code, format, reachability or padding invented. No new gameplay or research, and lead R01-AMBIGUOUS-RETURN-STUBS history retained as unresolved interpretation.

Output checkpoint manual-fallback-disassembly; map/state SHA499962c28180f674ae756d027609c0dc928d27eb8a0733446c81ae683ece30be. Fresh verification ok=true,byte_identical=true; ROM SHA unchanged4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b. Roles Code16643/Data146803/Text410/Image98304. Every PRG/CHR bank8192 classified/0 unknown, header16 Data; only PRG14+3Data and PRG15+1Data changed. Evidence/results: analysis/fallback-disassembly/conclusions.md and before/after-complement.json. Compact handoff: analysis/handoff-manual-fallback-disassembly.md. Prior curated commentary/source preserved unchanged. Commentary and subsequent workflow/editorial gates pending. No toolkit issues found for this phase; existing toolkit report retained. No toolkit edit, archive, publication or deletion. Disk24GiB free; scratch160KiB.

## Manual fallback final acceptance — 2026-12-13

Final editorial phase complete for checkpoint manual-fallback-disassembly; no classification/source-byte changes. All 599 current scaffold regions and 539 units accepted, reusing valid prior review credit. Independent current-map/state inventory check, fresh byte-identical verify/read, strict supported commentary audit and configured map/store validations passed. Classification 100.00% (262160/262160; zero unknown annotations), explicitly comprising 262156 evidence-backed plus four Data/Manual exception bytes with unresolved structural meaning. Final source SHA256 c30b11dfadeab8fc7fdc0d2259dfd1503fda0752eaeefaa8c6c21272db768248; map/state SHA256 499962c28180f674ae756d027609c0dc928d27eb8a0733446c81ae683ece30be. See analysis/handoff-manual-fallback-editorial.md, commentary/editorial-audit.md and analysis/fallback-editorial/. No remaining readability gap; coordinator conclusion/current-audit/archive options pending separately.


## Coordinator final handoff — explicit four-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unclassified). Evidence-backed structural coverage remains262156 bytes;4 bytes are explicitly authorized generic Data/Manual fallback with unknown meaning and unresolved prior structural ambiguity. Exact ranges122429..122431 and128836 were independently verified before annotation; no broader exception used.

Sequential fallback disassembly, full current-source commentary and separate final acceptance completed. Fresh checkpoint manual-fallback-disassembly and final commentary rebuild are byte-identical; configured map/store validations passed. Strict audit passed599 regions/539 units with editorial_audit=true and refreshed reading-after.asm. Coordinator independently checked no physical gaps/overlaps, exact Manual ranges, unchanged ROM and current source/map/state hashes. Current results: terminal-manual-fallback.md, completion-manual-fallback-audit.md and current-audit.json. Earlier terminal-incomplete records remain historical, explicitly superseded for current status only. No redirect research reopened; no other blocker converted to success.

Archive contract inspected read-only. archive-options.json retains the fallback conclusions and all final/historical results;48 Markdown files accounted for,29 additional selected,9 duplicate instructions omitted,0 unrecognized. archive-document-verification.json records the exact contract hash and selection. No archive, deletion, cleanup, publication or toolkit edit performed. All ROM/internal state/traces/source/assets remain local. No toolkit issues found.
