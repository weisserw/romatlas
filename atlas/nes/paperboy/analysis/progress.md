# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input is the initialized workspace, no prior checkpoint or incoming leads. Baseline pending.

## Pass 001 · Disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical section|Code|Data including text and image|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|6757|1435|0|3958|
|PRG 1|2262|5930|0|680|
|PRG 2|0|8192|0|0|
|PRG 3|87|8105|0|0|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|Total|9106|56446|0|4638|

No incoming leads or prior state. Verified [raw baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, using configured release and unchanged input. Validated internal [state](state.json) and [checkpoint map](../maps/pass-001.json), generated [source](../generated/pass-001/). Map SHA256 cc787e05bd5d99cd7950b770357e7b69d7e69f9d7a19a57d6752115560866c1b. Evidence on all 569 regions, 90 labels. Structural classification complete pending independent review. Full source commentary and editorial review outstanding. No residual gaps. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) links aggregate ROM instruction offsets in r1. Natural 1898 starts / 3803 bytes, combined 2280 / 4638 including 835 artificial-only bytes, static plus observed 4318 starts. No aggregate drops. Zero capacity intentionally discarded detail events (14,676,936 by obs4). Session-local snapshots are reproducible by route. Initial timeout interrupted a wait loop, no lost progress. A later attempted title restore had no saved snapshot due to that timeout, so two-player trial used a fresh start.

**Structural review.** CPU addresses below map to file offsets by subtracting $7FF0. CNROM switches CHR only. Header geometry and $80A4 writes establish four 8 KiB pattern banks. Vector words at file $800A..800F resolve NMI $8006, reset $8048 and IRQ $8047. Static discovery returned 405 candidates with unresolved indirect dispatch including $8044. [Walker](r1/walk.py) combines bounded toolkit decodes ([decode](r1/decode.py), local all.json), aggregate roots and static successors. $872F rearranges stacked returns for task pointer $86CC, NMI pointer $8716 and sprite $84EA. $8505 skips coordinates and terminated caption, $8261 consumes colors through negative marker, $80B3 uses key/address triples through zero. $8706 and $8722 save continuations. $867E dispatches task slots via $86BE. $9235 loads twenty handler and sprite pairs through $9356 and $937E into scheduler and display helpers. All resolve to coherent task routines including position updates, collisions, yields and returns. Counted spawn lists partition $93C0..947B. No overlapping decoded paths, BRKs or unofficial candidates accepted.

Separate static entries with unconfirmed reachability include $8000 scheduler loop, $823B Y/X PPU address writes and RTS, $8577 inline descriptor setup joining $8584, $97A0 decimal conversion using $97CE producing $0766..68, $97DD sprite header and placement for the same digits with yield to RTS, $A538 pulse sweep through eight periods with balanced task release. [Builder](r1/build.py) documents exact annotations and checks. Scripts describe the original empty-store pass only. [Final refinement](r1/refine.py) extends descriptor words through $9B1C, leaving selectors starting $9B1D.

**Data checks.** Three initial screen streams expand to 1024 bytes each. Across 18 unique section pointers the $81AA run grammar consumes each stream exactly to the next boundary with 62 output bytes per count unit. Independent sprite grids partition four remaining spans exactly by three header bytes plus width times height. $E100 derives sample registers and the initial level from five start/end pairs. Uniform FF intervals between objects are generic, without asserting linker intent. $9D1A..36 (file $1D2A..46) contains ascending sequences and clustered IDs between RTS and initialization. No direct consumer or conflicting target found, exact use unclear. No natural execution inferred from these structures. Editorial follow-up should distinguish task continuations from ordinary subroutine calls and explain the indexed data bases, including $9B18/$9B1C offsets.

## Round 1 · Commentary active

Input pass-001. No lead IDs consumed or produced by disassembly. Current-source review pending.

## Round 1 · Commentary handoff

Input and output checkpoint pass-001, map unchanged. ROM classification 100.00% (65,552 / 65,552 bytes). Current-source readability reviewed for all 569 regions including 9,106 code bytes. No deferred ranges or lead IDs consumed or produced. [Review and scope](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/round-1-verification.json) byte-identical. [Unresolved meanings](../commentary/uncertainties.md) include unreferenced sequences and static helper reachability. Redirect can examine the jump continuation if a suitable training capture exists. No structural conflict identified. Final editorial audit pending.

## Round 1 · Redirect active

Input pass-001 and verified round 1 commentary. No unknown intervals or incoming leads. Check outstanding structural questions and gameplay evidence.

## Round 1 · Redirect handoff

Pass-001 remains 65,552 / 65,552 classified, no unknown intervals or new proposals. [Research](redirect/r1-closure/handoff.md) reconciled aggregate coverage and tested the previously skipped training graphics selector and an artificial jump through landing. [Scenarios](scenarios.json) updated. No incoming or ready lead IDs. Proceed to final editorial audit and verification.

## Round 1 · Terminal handoff after final acceptance

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Input and output [pass-001](pass-001-verification.json) remain identical. All 569 regions have evidence, nonoverlapping physical coverage and Static or Observed provenance. Totals are 9,106 code, 23,191 other data, 487 text and 32,768 image bytes. The configured binary validated the internal store and current map. Both match the checkpoint and frozen commentary baseline. The original ROM hash still matches workspace.json.

[Redirect](redirect/r1-closure/handoff.md) closed the training question with artificial evidence. No outstanding [lead IDs](leads.json) or residual intervals. Pass-001 observed 4,638 instruction bytes including 3,803 from natural play. Additional [redirect trials](scenarios.json) are separate. Full gameplay coverage and natural reachability of static helpers remain unclaimed.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) complete. All 705 reviewed units cover the image. [Reading copy](../commentary/reading-after.asm) matches the accepted [source](../commentary/source/game.asm), SHA256 668f757f6792420cb76f1a9d114f179367bc7b43158a5d28131f547f78eac470. Fresh rebuild byte-identical. See [remaining semantic limitations](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the pass report, redirect plan with experiment corrections, and redirect handoff in addition to the automatic selections. No unrecognized scratch Markdown remains. The [game record](gameplay.md) documents the release sources. Disk check showed 22 GiB free and no workspace scratch folder. No archive execution, cleanup or publication.
