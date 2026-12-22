# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized workspace, no input checkpoint or prior leads. Baseline pending.

## Round 1 — disassembly finished
Input initialized store, verified baseline then output pass-001. Next phase commentary. No lead IDs in or out. See [compact handoff](d1/handoff.md), [scenario ledger](scenarios.json), [investigation](investigation.md) and [verification](pass-001-verification.json). Structural scope complete subject to review. Project incomplete pending readability and audit.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical bank|Code|Data including images and padding|Classified|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|7258|934|8192|0|4262|
|PRG 1|4489|3703|8192|0|2150|
|PRG 2|0|8192|8192|0|0|
|PRG 3|4|8188|8192|0|4|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|Total|11751|53801|65552|0|6416|

The Last Starfighter, CNROM fixed [0,1,2,3]. [Scenario ledger](scenarios.json) includes ordinary play, two-player selection, demo, artificial levels 8/15, forced landing and scoring, wrap and game over. 3,123 fetched opcode sites span 6,416 bytes including operands. Natural traces cover 2,497 sites and 5,117 bytes, artificial-only 626 sites and 1,299 bytes. Static-only code totals 5,335 bytes. No unknown complement. No toolkit issues found in [report](toolkit-issues.md).

Next review the entire [assembly](../generated/pass-001/game.asm) for procedure, branch and RAM names and useful behavior commentary. [Decoded listing](d1/list) marks fetched sites with stars. [Graph](d1/graph.py) and [region logic](d1/classify.py) document inline data and static boundaries. Preserve the evidence and avoid replaying the first-pass scripts over existing captures. Check the $A0A0 unreferenced column-like pair and internal graphics grouping during independent review. Reach of helper entries, precise record subdivisions, collision route and hidden endings remain unproven.

## Round 1 — commentary active
Input pass-001, no leads. Coordinator reported classification before transition.

## Round 1 — commentary finished

Input pass-001 → [verified local commentary](c1/verify.json) with refreshed reading copy. All 689 scaffold entries and 680 unit spans reviewed. ROM classification remains 100.00% (65552 / 65552 bytes classified, 0 bytes unknown). No lead IDs consumed or produced. [Handoff](c1/handoff.md) records the graphics checks and remaining questions. Next phase redirect. Final editorial audit pending.

## Round 1 — redirect active
Pass-001 and verified commentary c1, no pending lead IDs. Independent structural review requested.

## Round 1 — redirect finished
Pass-001 with c1 verification unchanged, 100.00% (65552 / 65552 bytes, zero unknown). No IDs consumed or produced. [Handoff](redirect/r1-boundaries/handoff.md) and [leads](leads.json) record independent checks, artificial approach success and editorial corrections. Final acceptance pending.

## Round 1 — final acceptance active
Input pass-001 with c1 review and r1-boundaries findings. No ready leads.

## Round 1 — terminal handoff, whole ROM complete

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Pass-001](pass-001-verification.json) remains the final structural checkpoint. [Independent reconciliation](current-audit.json) confirmed 11,751 code and 53,801 other bytes across the complete physical image. All intervals have evidence. The configured server and stock map validator passed. Frozen inputs match the checkpoint. Disassembly coverage was 6,416 instruction bytes including 1,299 artificial-only bytes. See the [scenario ledger](scenarios.json) for progression and the later controlled approach. [Redirect](redirect/r1-boundaries/handoff.md) produced no ready [leads](leads.json). No IDs consumed or produced at acceptance.

The [editorial audit](../commentary/editorial-audit.md) addressed the redirect findings. [Audit](../commentary/audit.json) passed all 689 regions and 773 unit spans. [Verification](../commentary/verification.json) confirms a byte-identical rebuild of the final [assembly](../commentary/source/game.asm). The [reading copy](../commentary/reading-after.asm) matches the source. [Open meanings](../commentary/uncertainties.md) include unaided landing and unconfirmed readers or asset uses. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for five additional Markdown documents, including the prior uncertainty record referenced by the final review. No disposable Markdown remained. Local-only handoff, no archive or publication performed. At handoff 22 GiB free, scratch 5.6 MiB retained per user instructions.
