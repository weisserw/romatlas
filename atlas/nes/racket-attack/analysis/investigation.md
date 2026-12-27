# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • incomplete, verified

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

[Internal map](state.json) contains 27,154 code bytes (8,079 Observed including artificial scenarios, 19,075 Static) and 366,077 non-code (145,868 Data, 131,072 Image, 89,121 Padding, 16 Text). Header 16/0 classified/unknown, PRG 00–13 and 15–31 each 8192/0, PRG 14 8191/1, CHR 00–15 each 8192/0. [Bank ledger](pass1/banks.md). Execution, readability and editorial gates separate. No incoming lead IDs or failed leads.

[Scenarios](scenarios.json), [log](pass1/play.log) and [gameplay](gameplay.md) record routes, gains and evidence. Normal 1P clay progressed from 244 traced instruction offsets at boot to 717 at menu, 1147 at match load, 1921 during serve and 2535 by scrolling rally. Additional routes cover profiles, Continue, two-controller grass, artificial hard-court final and champion. Later matches use the same engine. Broad play yielded no flow into the residual. [Static evidence](pass1/evidence.md) covers dispatcher, bank assumptions, boundaries and independent contracts.

Only file $1CFF8 (PRG 14, CPU $CFE8 with [0,1,14,15]) remains unknown. $60 between unconditional JMP $CFC2 and next menu handler, no established inbound edge. Redirect should assess structural return versus spare byte using independent menu layout evidence. Rounding to 100% does not complete classification. Proceed to current-source commentary.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical to input SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. map.validate succeeded before save and export, checkpoint validated and rebuilt [map](../maps/pass-001.json) SHA-256 c2b44cb29f56ac19e988912fc44f4b7491625317ef8f47cdb1e6592a1751e57b to [source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) records one confirmed protocol mismatch NES-01, no suspected bugs, missing features or blockers. Use full buttons arrays.

## Round 1 redirect • pass-001 incomplete
[Review and exact ledger](redirect/r1-footer/review.md) • [decoded comparisons](redirect/r1-footer/check.log) • [leads](leads.json). Compared stack and dispatch contracts, JMP/RTS analogues including backward branches, data references, alignment and state writers. No ready IDs, zero bytes proposed or accepted. Only $1CFF8 in PRG 14 remains ambiguous between a detached RTS and spare storage. No revised test survived review. No map, source, coverage or gameplay changes. [Toolkit report](toolkit-issues.md) retains one confirmed mismatch NES-01, no suspected bugs, missing features or blockers.

## Round 2 disassembly • pass-002 verified under user exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

This count includes one user-authorized fallback. The 393,231 evidence-backed bytes remain unchanged, with 27,154 code (8,079 Observed and 19,075 Static) and 366,077 Static non-code. The physical complement of [pass-001](../maps/pass-001.json) was independently checked against the input size and matched exactly [[118776,1]], one byte within the ten-byte cap. The user waived structural proof for this batch only. Applied map.annotate as generic Data, Manual, confidence 0, meaning unknown, at file [$1CFF8,$1CFF9), PRG 14, CPU $CFE8 under [0,1,14,15]. The [prior review](redirect/r1-footer/review.md) found the tail jump skips $60 and no required return reaches it. Detached RTS versus spare storage remains unresolved. No new execution claims, gameplay or research. No [lead IDs](leads.json) open or attempted.

| Physical unit | Proven | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG 00–13 each | 8192 | 0 | 8192 | 0 |
| PRG 14 | 8191 | 1 | 8192 | 0 |
| PRG 15–31 each | 8192 | 0 | 8192 | 0 |
| CHR 00–15 each | 8192 | 0 | 8192 | 0 |

Validated [saved state](state.json) after reload and validated the [checkpoint map](../maps/pass-002.json). Both and [current export](../maps/current.json) share SHA-256 ba684110b392894f82c825bbd9817e11ebac63552ead5556c99a8c962fd34c5d. [Verification](pass-002-verification.json) and direct comparison confirm the [generated source](../generated/pass-002/game.asm) rebuild matches input SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. Handoff to commentary for pass-002. [Toolkit issues](toolkit-issues.md) retains NES-01, one confirmed mismatch, no new findings or blockers.
