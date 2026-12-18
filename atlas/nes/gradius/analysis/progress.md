# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace without a baseline. No prior phase handoff or consumed lead. Output and verification pending.

## Round 1 disassembly • incomplete • pass-001b

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

| Physical area | Code | Non-code including text and image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4666 | 3522 | 4 |
| PRG 1 | 5558 | 2634 | 0 |
| PRG 2 | 3160 | 5032 | 0 |
| PRG 3 | 918 | 7274 | 0 |
| CHR 0, 1, 2, 3 each | 0 | 8192 | 0 |
| Total | 14302 | 51246 | 4 |

[State](state.json) has 187 nonoverlapping Static regions with structural evidence throughout. Data 18462, Text 16, Image 32768. CNROM PRG slots [0,1,2,3] throughout, CPU = file + $7FF0 for PRG. [Baseline](baseline-verification.json) and [first checkpoint](pass-001-verification.json) rebuilt identically. The initial text split omitted $CF4C and FE at $CF4D from the ending stream. Corrected with map.remove and map.annotate. Validated state, [current map](../maps/current.json) and [pass-001b](../maps/pass-001b.json) SHA-256 73592f7b6708ed4c9743fecb17460ec0b507882fe6656406a2e8416a1b9297e5. [Final verification](pass-001b-verification.json) confirms byte-identical [assembly](../generated/pass-001b/game.asm), unchanged input SHA-256 cda334d473ae84fbda5df431e6618b46d9541da9fc572bd9035dccfb0df4e33d. Full source commentary and editorial review pending.

[Scenarios](scenarios.json) document 19 bounded runs, evidence, snapshots and per-route gains. Accepted fetch sites 2254 natural including demo (4607 instruction bytes), 2928 union including assisted (6106 bytes). Trace capacity zero, detail intentionally dropped, no aggregate losses. Initial full-trace 230-frame attempt timed out. Segmented trace tails retained instead. Original launch/flight commands used singular fields, yielding neutral input. Replay the effective route in scenarios with buttons arrays, as used for every later run. [Gameplay](gameplay.md) covers later stages and ending shortcuts. No incoming leads or prior rejections.

Four single-byte gaps in PRG 0 at physical $03F3, $044E, $08A7, $08C5 (CPU $83E3, $843E, $8897, $88B5), all $60. First pair follow existing returns, next follows screen pointers, last follows HUD dispatch words. No direct calls or observed fetches, and their preceding routines either return, consume table records or transfer indirectly. Standalone return stubs, redundant epilogues and data remain competing interpretations. Redirect can compare recurring placement relative to small helpers and nonreturning table dispatch with analogous anchored cases, or check for biased/computed entry contracts. A lone opcode alone cannot resolve the role. Continue with full-source commentary and redirect. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001b verified. No lead IDs consumed or produced by disassembly. Full current-source review pending.

## Round 1 • commentary handoff • pass-001b

Current-source readability complete for all 191 physical regions, including explanations of the four unknown bytes. [Review](../commentary/review.json) covers 378 units. [Handoff](../commentary/progress.md) records the edits, [fresh byte-identical build](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). Input and output structural checkpoint pass-001b unchanged. ROM classification remains 99.99% (65548 / 65552 bytes classified, 4 unknown). No lead IDs consumed or produced. No toolkit issues found. Final editorial acceptance remains pending.

Redirect should examine the four single-byte gaps per [uncertainties](../commentary/uncertainties.md), especially the contracts around DivideMotion, ClearIndirectRange, ScreenDirectories and HudHandlers. No other source ranges deferred. Gameplay references and assisted-run limitations unchanged.

## Round 1 — redirect active

Input pass-001b and verified round 1 commentary. No prior redirect leads. Investigate four residuals and connected contracts, including rejection review before any terminal recommendation.

## Round 1 • redirect handoff • pass-001b • incomplete

ROM classification: 99.99% (65548 / 65552 bytes classified, 4 unknown). No changes to checkpoint, map, source or verification. Zero proposed and accepted bytes. [Leads](leads.json) has no new, updated or ready IDs. Current-source review complete, final editorial gate pending.

[Rejection review](redirect/001-returns/review.md) and [primary evidence](redirect/001-returns/audit.txt) cover the exact complement, PRG 0 file $03F3, $044E, $08A7 and $08C5 (CPU $83E3, $843E, $8897, $88B5). Neither helper needs two returns. Screen and HUD words have exact extent and no supported trailer. The single apparent pointer is literal tile data. Full dispatch, stack and anchored return comparisons do not distinguish spare code from separators. No credible revised structural test remains on present evidence. Coordinator review requested.

[Scenarios](scenarios.json) now include assisted continue and stage 5 segment updates. The first audio gate edit failed, clearing the active request too allowed restart. New sampled sites 424, union 3352 (7038 instruction bytes), natural sample unchanged at 2254 (4607 instruction bytes). No new classification. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — coordinator rejection review and final acceptance

I reproduced [the primary checks](redirect/001-returns/audit.txt) exactly and inspected the [rejection review](redirect/001-returns/review.md) against the source and the graph. The first two ordinary exits reach earlier RTS instructions. The other two bytes sit beyond bounded word lists, with no return to the dispatch trailer. The apparent screen pointer is two literal tile writes. Unlike the separately anchored return at CPU $AE70, none has a branch or dispatch contract. Repetition across these four sites suggests a convention but does not distinguish an emitted redundant return from a separator. No independently supported non-code run extends across these isolated bytes. This leaves the local structural ambiguity intact even without requiring runtime entry. No ready classification method remains. Both map validations passed and the frozen map and state match pass-001b. Final editorial acceptance follows on this same checkpoint.

## Round 1 • final commentary acceptance • pass-001b

[Editorial audit](../commentary/audit.json) passed on unchanged pass-001b with 191 regions and 378 reviewed units. The [fresh verification](../commentary/verification.json) matches the original 65,552-byte input and the [reading copy](../commentary/reading-after.asm) was refreshed. [Editorial handoff](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md) cover the four unresolved returns or separators, assisted continue and stage-five wave, and static shortcut path. No lead IDs consumed or produced. No toolkit issues found. Classification remains 99.99% (65548 / 65552 bytes classified, 4 unknown). No structural changes or archive actions.

## Round 1 — terminal handoff, ROM incomplete

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

Final checkpoint [pass-001b](pass-001b-verification.json). The four PRG 0 bytes at $03F3, $044E, $08A7 and $08C5 remain unknown after [redirect-001](redirect/001-returns/review.md). [Lead inventory](leads.json) has no ready actions. The coordinator verified the exact complement and identity of both current and frozen maps, the audited source digest, refreshed reading copy and original input digest. [Commentary](../commentary/progress.md) passed [final acceptance](../commentary/audit.json). The [document selection](../archive-options.json) retains both the redirect plan and review in addition to standard final documents. No disposable Markdown required omission. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 • disassembly handoff • pass-001b → pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof. The user authorized **only** decimal physical [offset, length] pairs `[[1011,1],[1102,1],[2215,1],[2245,1]]` as generic Data with Manual provenance and unknown meaning. Before editing, the internal state, current export and [pass-001b](../maps/pass-001b.json) matched byte for byte. An independent scan across all 65,552 physical bytes found exactly these four one-byte gaps, within the ten-byte limit.

In CNROM PRG 0 with effective PRG slots [0,1,2,3], file $03F3, $044E, $08A7 and $08C5 map to CPU $83E3, $843E, $8897 and $88B5 respectively. The first two follow helper returns, the others follow screen and HUD words. The [prior review](redirect/001-returns/review.md) and [checks](redirect/001-returns/audit.txt) leave return versus separator unresolved in all four cases. The four map.annotate additions (IDs 190–193) carry zero confidence in an independent structural interpretation. No execution, reachability, format or semantic claim follows. The original 187 Static regions covering 65,548 bytes are unchanged.

| Physical area | Code | Data, text and image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4666 | 3526 | 0 |
| PRG 1 | 5558 | 2634 | 0 |
| PRG 2 | 3160 | 5032 | 0 |
| PRG 3 | 918 | 7274 | 0 |
| CHR 0, 1, 2, 3 each | 0 | 8192 | 0 |
| Total | 14302 | 51250 | 0 |

All 191 regions cover the image once. Data 18,466, Text 16, Image 32,768. No [lead IDs](leads.json) consumed or produced and no new gameplay or redirect research. [Sampled execution](scenarios.json) remains 2,254 natural sites (4,607 instruction bytes) and 3,352 sites including assisted runs (7,038 bytes).

Validated [internal state](state.json) and [portable export](../maps/current.json). Both match [pass-002](../maps/pass-002.json), SHA-256 `73e1a94e73130ebab9977e3003d49e0682dafe39868ada70028627f0ed85774c`. [Verification](pass-002-verification.json) confirms the [fresh assembly](../generated/pass-002/game.asm) rebuilt byte-identically against the unchanged input, SHA-256 `cda334d473ae84fbda5df431e6618b46d9541da9fc572bd9035dccfb0df4e33d`. Current-source commentary and editorial acceptance pending for pass-002. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 • commentary handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Prior commentary](round-1/commentary/) preserved in full. [Current commentary](../commentary/progress.md) covers all 191 regions and 378 units with no deferred ranges. The two helper tails and two directory tails now have user-authorized Manual Data headers. Their [roles remain unresolved](../commentary/uncertainties.md). All 187 Static records and their dependencies are unchanged. [Fresh verification](../commentary/verification.json) passed byte for byte and the [reading copy](../commentary/reading-after.asm) was refreshed. No lead IDs consumed or produced. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Final editorial acceptance remains pending.

## Round 2 • redirect closeout • pass-002

[Checkpoint](../maps/pass-002.json) covers all 65,552 bytes exactly once (100.00%, zero unknown). Disassembly already recorded four one-byte Manual Data exceptions in PRG 0 at file $03F3, $044E, $08A7 and $08C5. The [prior review](redirect/001-returns/review.md) and [audit](redirect/001-returns/audit.txt) still apply. Both helpers exit earlier and neither word list consumes a trailer. Spare returns and separators remain possible. No evidence changed and no experiments were repeated.

[Redirect-002](leads.json) added, updated and readied no leads. Zero bytes proposed or accepted by redirect. Final editorial acceptance remains pending on pass-002.

## Round 2 • final editorial acceptance • pass-002

[Strict audit](../commentary/audit.json) passed on 191 reviewed regions and 378 units. [Fresh verification](../commentary/verification.json) matched the 65,552-byte input byte for byte. Confirmed the refreshed [reading copy](../commentary/reading-after.asm) contains the audited source. The [editorial review](../commentary/progress.md) leaves no deferred ranges. Four Manual Data bytes remain of [unknown meaning](../commentary/uncertainties.md) under the user exception. No map changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal handoff • pass-002 • complete under the explicit exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The [checkpoint](pass-002-verification.json) preserves all 65,548 evidence-backed bytes. Only the [four authorized bytes](investigation.md) at decimal offsets 1011, 1102, 2215 and 2245 are Manual Data. Their code versus data distinction remains unproven. The [rejection review](redirect/001-returns/review.md) still applies. No outstanding [leads](leads.json) or editorial ranges.

The coordinator confirmed exact coverage, both map validations, unchanged input, identical frozen and current maps, [strict audit](../commentary/audit.json), matching source digest and [reading copy](../commentary/reading-after.asm). [Archive options](../archive-options.json) account for all 16 Markdown files under analysis and commentary. The redirect plan and review and the prior commentary handoff and uncertainties are selected. Only superseded copies of phase instructions are explicitly omitted. The Gradius profile agrees with the [US release references](gameplay.md). No archive, publication, toolkit changes or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
