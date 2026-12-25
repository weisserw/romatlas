# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## R1 disposition at pass-001

[Redirect review](redirect/r1-returns/review.md) and [plan](redirect/r1-returns/plan.md) close the current investigation. The six offsets in the review remain ambiguous. No ready lead or outstanding experiment. [Gameplay](gameplay.md) records the successful follow-up report and credits routes. [Current counts](pass-001-audit.json) include 1,742 additional instruction bytes from R1, all inside existing code. No classification changes.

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
