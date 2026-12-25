# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no baseline or incoming leads. Worker d1 owns first pass and verification.

## Round 1 disassembly handoff — pass-001, incomplete

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

42,960 code and 481,338 non-code. All 837 regions have structural evidence. Sampled instruction fetches cover 13,235 instruction bytes at 6,220 starts, including artificial scenarios. Unedited runs alone cover 6,851 bytes at 3,320 starts. Raw fallback contributes zero. Header 16 data and CHR banks 0–31 each 8192 image bytes, zero code or unknown.

[Evidence, unresolved offsets and redirect tests](d1-report.md) · [31 scenario routes, gains and captures](scenarios.json) · [Gameplay](gameplay.md). No incoming leads. Natural intro, chair movement, menus, pause and reset. Assisted room transitions, Sutekh combat and prison epilogue. Report screen incomplete. Next full commentary then redirect the six ambiguous RTS bytes. No editorial completion claimed.

Internal map.validate passed, state saved and exported. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. [Map](../maps/pass-001.json) · [source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| PRG | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 1450 | 6742 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 5283 | 2909 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 |
| 14 | 0 | 8192 | 0 |
| 15 | 0 | 8192 | 0 |
| 16 | 0 | 8192 | 0 |
| 17 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 |
| 19 | 0 | 8192 | 0 |
| 20 | 0 | 8192 | 0 |
| 21 | 0 | 8192 | 0 |
| 22 | 0 | 8192 | 0 |
| 23 | 0 | 8192 | 0 |
| 24 | 0 | 8192 | 0 |
| 25 | 4068 | 4124 | 0 |
| 26 | 7672 | 517 | 3 |
| 27 | 3700 | 4492 | 0 |
| 28 | 2265 | 5927 | 0 |
| 29 | 7738 | 454 | 0 |
| 30 | 5617 | 2573 | 2 |
| 31 | 5167 | 3024 | 1 |

## Round 1 commentary active

Input pass-001, no lead IDs produced or consumed in D1. Coordinator verified physical union and current map hash.

## Round 1 commentary handoff • pass-001

[Current source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) cover all classified ranges. Reviewed all 843 [inventory entries](../commentary/review.json), with 1,508 unit slices covering the entire image. [Scope and examples](../commentary/progress.md) · [limitations and redirect question](../commentary/uncertainties.md) · [fresh byte-identical verification](c1-verification.json). Frozen map and state still match. No new scenarios, lead IDs, classification changes or pending classified ranges. The six ambiguous returns remain unknown at the D1 offsets. Next is redirect. Editorial acceptance remains pending. No toolkit issues found in commentary. [Toolkit report](toolkit-issues.md).

## Round 1 redirect active

Input pass-001, C1 rebuild independently compared with ROM. Six singleton questions, no incoming lead IDs.

## Round 1 redirect handoff • incomplete

Pass-001 unchanged. ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

[Review, exact complement and rejection reasons](redirect/r1-returns/review.md) • [checks](redirect/r1-returns/check.txt) • [leads](leads.json). Added blocked r1-trap, r1-contact, r1-hit, r1-raster, r1-text, r1-demo. Zero proposed or accepted bytes. No ready leads. Split dispatch, saved returns, paired literals, trap and redundant exit comparisons did not distinguish code from boundary bytes. [Nine artificial routes](scenarios.json) added readable reports, both credits presentations and press-trap dialogue, with no residual fetch. [Gameplay](gameplay.md). No toolkit issues found. [Report](toolkit-issues.md). No map, source, verification or editorial status changes. Coordinator rejection review pending.

## Coordinator rejection review and editorial acceptance input

I accept [R1](redirect/r1-returns/review.md) as structurally exhausted on pass-001. I checked the six source windows, descriptor indexing, message stack restoration, [vector and comparator outputs](redirect/r1-returns/check.txt) and their [construction](redirect/r1-returns/check.py). The twenty independently targeted comparators explain why adjacent RTS instructions were accepted elsewhere. Their direct edges are sufficient evidence there, without requiring a caller in principle. Here the existing exits and demo restart already discharge the control contracts. The palette reads start beyond the trap tail, and the action directory skips the message singleton. Rechecking the five code islands together weakens the arbitrary constant hypothesis but leaves spare exits and separator bytes consistent with the same facts. Parity varies and no independent alignment constraint applies. Forced entry would assume the claim. No concrete changed premise or useful experiment left. The six leads are individually unresolved, with no pending investigation work. Proceed to final editorial acceptance on unchanged C1, accounting for R1 report and credits results.

## Editorial acceptance after R1 • pass-001 unchanged

[Final commentary audit](editorial1-audit.json) passed, including 843 reviewed regions, 1,508 unit slices, fresh byte-identical verification and refreshed [reading copy](../commentary/reading-after.asm). [Editorial record](../commentary/progress.md) and [limitations](../commentary/uncertainties.md). Corrected sprite dispatch and credit actor selection, incorporated readable reports and the press-room evidence, and preserved the failed shortcut distinctions. No structural edits or new runs. Six unknown bytes remain. No toolkit issues found. [Toolkit report](toolkit-issues.md).

## Terminal handoff • round 1 • classification incomplete

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

Final checkpoint [pass-001](../maps/pass-001.json) matches [current map](../maps/current.json), internal store and frozen commentary inputs. Both validators returned ok. [Physical audit](pass-001-audit.json) confirmed 42,960 code and 481,338 non-code bytes. Across 40 [scenarios](scenarios.json), 7,037 distinct instruction starts covered 14,977 bytes including assisted runs, 6,851 bytes unassisted. Six separate physical bytes remain unknown at $344ED, $355FF, $357C7, $3C19B, $3D75F and $3E80E. All [lead dispositions](leads.json) are preserved in the [rejection review](redirect/r1-returns/review.md). No ready proposals or outstanding phase work.

[Commentary audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current source SHA-256 09edee8b9dff3ebe1c275e0d876967443c384d987bf5225c0801f90194104e4c. Independently checked unit partition, reading copy and original image identity. [Archive options](../archive-options.json) cover all additional Markdown and publication metadata. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly handoff • pass-002

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

This map total includes **six user-authorized exceptions**. Evidence supports 524,298 bytes (42,960 code and 481,338 non-code). The map records 481,344 non-code bytes including six Manual Data singletons of unknown meaning at confidence zero. All 837 prior annotations are unchanged. The six new records document the authorization and uncertainty. Full structural proof remains incomplete.

I recomputed the physical complement of pass-001 including the header, checked the ten-byte ceiling and exact match below, then used map.annotate only on those six bytes. The [R1 review](redirect/r1-returns/review.md) found that each $60 after a transfer could be a spare RTS or a boundary byte. Existing exits, vectors and table bounds did not distinguish them. The [lead hypotheses](leads.json) remain blocked pending discriminating evidence. The user authorized the mapping choice only. No new reachability, padding or consumer claim follows.

| File offset | Length | PRG | CPU alias | ID | Lead |
|---:|---:|---:|---|---:|---|
| 214253 ($344ED) | 1 | 26 | $C4DD | 838 | r1-trap |
| 218623 ($355FF) | 1 | 26 | $D5EF | 839 | r1-contact |
| 219079 ($357C7) | 1 | 26 | $D7B7 | 840 | r1-hit |
| 246171 ($3C19B) | 1 | 30 | $818B | 841 | r1-raster |
| 251743 ($3D75F) | 1 | 30 | $974F | 842 | r1-text |
| 256014 ($3E80E) | 1 | 31 | $E7FE | 843 | r1-demo |

[Physical audit by bank](current-audit.json). Each PRG bank has 8,192 classified bytes and zero unknown. PRG 26 now has 7,672 code and 520 data including three exceptions. PRG 30 has 5,617 code and 2,575 data including two exceptions. PRG 31 has 5,167 code and 3,025 data including one exception. All other rows match the round 1 disassembly table. The header contains 16 data bytes and each CHR bank 0–31 contains 8,192 image bytes with zero unknown.

No new experiments. The [pass-001 audit](pass-001-audit.json) covers 40 [scenarios](scenarios.json) and 7,037 instruction starts spanning 14,977 bytes including assisted runs, 6,851 bytes unassisted. Internal map.validate and checkpoint validation passed. Saved state and export match [pass-002](../maps/pass-002.json). The [fresh rebuild](pass-002-verification.json) and direct comparison both confirmed byte identity. Next review the [current source](../generated/pass-002/game.asm) in commentary. Editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff • pass-002

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The total includes the six user-authorized Manual Data exceptions above. Their meanings remain unknown. Preserved [round 1](round-1/commentary/) and reconciled [all current source](../commentary/progress.md) by physical range and bank context. All 843 regions and 1,508 unit slices are reviewed. DisplaySpinTail and DemoAbortTail now explicitly distinguish the manual choice from a possible spare return. No deferred ranges, new leads or changes to the [prior checks](redirect/r1-returns/review.md). Fresh [verification](../commentary/verification.json) passed byte-identically and the [reading copy](../commentary/reading-after.asm) is current. Redirect closure is next. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## R2 closure

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) matches current. Sorted physical intervals cover the image exactly once. The original 837 regions are unchanged. IDs 838–843 match the six blocked hypotheses above one for one. They remain user-authorized Manual Data of unknown meaning, with zero confidence. Redirect proposed and accepted zero additional bytes.

The [current source](../commentary/source/game.asm) matches [C2 verification](../commentary/verification.json). Its six uncertainty notes preserve the [R1 review](redirect/r1-returns/review.md) and [comparison results](redirect/r1-returns/check.txt). Existing exits and dispatch bounds still leave spare returns and separator bytes indistinguishable. No new transfer or consumer evidence changes those findings. The [progression record](scenarios.json) carries forward without replay. No [leads](leads.json) added, updated or ready. Proceed to final editorial acceptance.

## Round 2 final editorial acceptance • pass-002

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Includes six authorized Manual Data exceptions of [unresolved meaning](../commentary/uncertainties.md). [Final audit](editorial2-audit.json) passed on 843 regions and 1,508 unit slices. Fresh rebuild matched the input byte for byte. Checked the [reading copy](../commentary/reading-after.asm) against the final source. Clarified repeating mask writes and contact, impact and demo branches. [Editorial record](../commentary/progress.md). No outstanding editorial work or new [toolkit issues](toolkit-issues.md).

## Round 2 terminal handoff • pass-002 • authorized exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The map covers all bytes under the user's exception. Evidence supports 524,298 bytes. The six Manual Data records in the round 2 table remain structurally ambiguous. [Retained conclusions](investigation.md) and the [R1 rejection review](redirect/r1-returns/review.md) explain why spare returns and boundary bytes still fit. R2 reused that review. None of the six [hypotheses](leads.json) gained evidence or became ready. No change to execution coverage or bank context.

The internal store, [current map](../maps/current.json), [checkpoint](../maps/pass-002.json) and frozen commentary inputs match SHA-256 a5a887a27401dbe015c9116e5c4a84c0754abc5f78ce8379281d619f3dab2dc3. Store and map validators passed. The [strict audit](../commentary/audit.json) passed again with the final [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm). Independent partition checks covered every byte once at both region and unit level. Relinking the checkpoint and commentary separately reproduced the unchanged ROM byte for byte.

[Archive options](../archive-options.json) retain the exception and verified Nightshade profile. All 17 Markdown paths accounted for under the toolkit selection rules. The five additional documents include the prior commentary handoffs and D1/R1 results. Only the three superseded instruction copies are marked for omission. No archive, publication, toolkit modification or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
