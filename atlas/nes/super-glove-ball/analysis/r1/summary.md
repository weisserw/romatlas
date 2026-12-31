
## Pass 1 — structural classification complete, editorial work pending

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| PRG 8 KiB | Code | Data incl. graphics/text/padding | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 155 | 8037 | 8192 | 0 | 36 |
| 1 | 424 | 7768 | 8192 | 0 | 424 |
| 2 | 1260 | 6932 | 8192 | 0 | 996 |
| 3 | 298 | 7894 | 8192 | 0 | 40 |
| 4 | 1134 | 7058 | 8192 | 0 | 1121 |
| 5 | 532 | 7660 | 8192 | 0 | 483 |
| 6 | 63 | 8129 | 8192 | 0 | 63 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 2188 | 6004 | 8192 | 0 | 73 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 1990 | 6202 | 8192 | 0 | 239 |
| 11 | 0 | 8192 | 8192 | 0 | 0 |
| 12 | 2939 | 5253 | 8192 | 0 | 678 |
| 13 | 5455 | 2737 | 8192 | 0 | 1017 |
| 14 | 6851 | 1341 | 8192 | 0 | 4098 |
| 15 | 2412 | 5780 | 8192 | 0 | 1467 |
| Total | 25701 | 105387 | 131088 | 0 | 10735 |

All 588 non-overlapping regions have evidence, 86 labels. [Internal map](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-001.json) match. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically. Validation passed and [source diagnostics](../generated/pass-001/diagnostics.json) are empty. [Count method](r1/report.py) checks the physical union against the original file and the observed subset against trace contexts. Source [game.asm](../generated/pass-001/game.asm) awaits commentary and full editorial verification. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Routes](scenarios.json) and [gameplay](gameplay.md) document natural title and first-room play, modified later rooms, encounter, exit, bonus, game over, high scores and ending. 12,012 structural instruction starts, of which 5,093 were fetched in sampled windows. Natural 3,055 starts / 6,386 bytes, additional artificial 2,038 starts / 4,349 bytes. Remaining 14,966 code bytes static only. No claim of complete execution. Contexts and scripts in r1, detailed reasoning in [investigation](investigation.md). Next, review every source region for commentary with special attention to dispatch conventions, mixed graphics transfers, actor handlers, frame callbacks and recurring data. Full workflow completion pending.
