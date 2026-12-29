# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no checkpoint or leads yet. Baseline pending.

## Round 1 disassembly • pass-001 verified

ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown).

Structural and rebuild checks passed. Full-source commentary and editorial gates pending. Internal state has 580 evidence-bearing regions, 95 labels, 39,954 Code, 16,684 Data, 8,914 Padding and 32,768 Image bytes. [Baseline](baseline-verification.json) verified once. Internal map.validate, save to [state](state.json), export and stock validation succeeded. [Map](../maps/pass-001.json) SHA-256 67df6055a1f303833616b23acd5ebc86ff841c8fb0cb58dec6fe971e166ea9f0. [Generated game.asm](../generated/pass-001/game.asm) [verified byte-identical](pass-001-verification.json) SHA-256 467d803f6be0309de23d44fbc76f49a0b0707f4474836fc25b4f1dcd49e6aefa.

[Scenarios](scenarios.json) cover title, both games, single and multiplayer, ingredient replay, success, failure, 60-bomb tier, terminal scores and player handoff. 3,151 unique ROM opcode starts spanning 6,509 bytes including 830 starts spanning 1,734 bytes in unmodified title samples. Further observed coverage uses artificial RAM scenarios. Other code static. No evidence that the duplicate page is naturally selected. No separate credits demonstrated. No initial leads. [Investigation](investigation.md) records bank and table proofs and uncertainties. [Toolkit issues](toolkit-issues.md) lists NES-001, one missing feature for Power Pad input, no confirmed or suspected bugs and no classification blockers.

Next phase should review the entire current listing, including duplicate page, inline dispatch and NMI contracts. Verify fresh checkpoint after commentary. No pending disassembly leads.
|8 KiB bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|8044|148|0|
|PRG 1|2998|5194|0|
|PRG 2|8044|148|0|
|PRG 3|2998|5194|0|
|PRG 4|7790|402|0|
|PRG 5|6298|1894|0|
|PRG 6|3756|4436|0|
|PRG 7|26|8166|0|
|CHR 0–3 each|0|8192|0|

## Round 1 — commentary active

Input pass-001. No leads consumed or produced in disassembly. Full review pending.

## Round 1 commentary complete

[Handoff](handoffs/round-1-commentary.md) on unchanged pass-001. All 580 regions reviewed, 793 named units, no deferred ranges. [Final verification](c1/final-verification.json) byte-identical with SHA-256 467d803f6be0309de23d44fbc76f49a0b0707f4474836fc25b4f1dcd49e6aefa and [reading copy](../commentary/reading-after.asm) refreshed. Existing evidence and scenarios reused. [Uncertainties](../commentary/uncertainties.md) recorded. No new leads or toolkit issues. NES-001 remains open. Redirect and final editorial acceptance pending.

## Round 1 — redirect active

Input pass-001 plus verified round 1 commentary. No ready leads or unknown ranges.

## Round 1 redirect complete

[Handoff](handoffs/round-1-redirect.md) and [attempt r1-context](redirect/r1-context/review.md) on unchanged pass-001. Independently checked transfers from mapped views, observed provenance, bank guards and encoded boundaries. 98,320 classified, 0 proposed, 0 unknown. No leads added or revised. No new toolkit findings, [NES-001](toolkit-issues.md) remains open. Final editorial audit and verification pending.

## Round 1 terminal handoff — whole ROM complete

ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json) unchanged through commentary and redirect. Store and portable map validated again. The redirect checks reproduced exactly with no unresolved [leads](leads.json). All 580 regions carry evidence. [Editorial review](../commentary/editorial-audit.md) incorporated the supported corrections in both title placements and the audio and input code. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed on the maintained source, with fresh [reading copy](../commentary/reading-after.asm). Rebuilt SHA-256 467d803f6be0309de23d44fbc76f49a0b0707f4474836fc25b4f1dcd49e6aefa.

Observed coverage remains 6,509 code bytes, including RAM-assisted routes. [NES-001](toolkit-issues.md) is a missing Power Pad feature. Natural timing, selection of the duplicate page and some art meanings remain uncertain. No classification blockers. [Archive options](../archive-options.json) retain the phase handoffs and redirect plan and conclusions. No unrecognized scratch Markdown. No archive or publication performed.
