# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized workspace, no checkpoint or incoming leads.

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

## Round 1 — commentary in progress

Disassembly output and commentary input pass-001, map SHA-256 5fd1a660df2fb18f9226e00445a0fda6d64e103e91bf77fc52ea7d8eb853fe63. No redirect IDs consumed or produced. Coordinator checked physical union, checkpoint hash and verification. Percentage reported before commentary.

## Round 1 — redirect in progress

[Commentary handoff](../commentary/progress.md) on unchanged pass-001, [verified](../commentary/verification.json) byte-identically, source SHA-256 832f0cc7b47004ff90dd32f8c8dd54c6bb49b65f7b4b8e0e6f118b03f560100b. All 588 regions covered. Checked the effect packet and command limit correction, boss depth/pose logic, room cursor and page changes, and NMI transfer loop in the reading copy. No pending ranges or lead IDs. Redirect input pass-001 with empty unknown complement and [interpretation limits](../commentary/uncertainties.md).

## Round 1 — terminal handoff, whole ROM complete

[Redirect r1-check](redirect/r1-check/review.md) on unchanged pass-001 checked direct and indirect targets, parsed all room intervals and added controller selection, assisted score entry and room 115 loader evidence to [scenarios](scenarios.json). [Lead history](leads.json) has no consumed, produced or ready IDs. Empty unknown complement. No further structural proposal. Incorporated the zero auxiliary counts and room 115 exception in [source](../commentary/source/game.asm). Four trailing bytes remain data of uncertain purpose.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](../maps/pass-001.json), counts and sampled execution above. Both store and portable map validated. [Editorial review](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) passed for 588 regions and 881 review units with a fresh byte-identical [rebuild](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). Source SHA-256 09b502548ffdf0534d751a9ca70554a7baaa5206e768ebea389b46bf5621d856. See [interpretation limits](../commentary/uncertainties.md). No toolkit issues found in [report](toolkit-issues.md). [Document selection](../archive-options.json) preserves both additional handoffs. No archive or publication performed.
