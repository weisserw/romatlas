# Final coordinator handoff

Outcome: workflow finished after four rounds. No ready lead remains.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Final checkpoint: `pass-007` (maps/pass-007.json = maps/current.json = analysis/state.json = commentary/baseline.json).
The commented source in commentary/source/ assembles byte-identically and the strict editorial audit passes
(8,074 regions, 4,367 routine units reviewed). input/game.nes is unchanged.

## Rounds
| Round | Checkpoint | Result |
|---|---|---|
| 1 | pass-004 | The first claim of 100% was wrong: 82 code bytes were filed as data. Fixed; 7 bytes returned to unknown. |
| 2 | pass-005 | The 7 bytes accepted as unused RTS. An independent review found no structural error, but 22% of 78 sampled comments wrong. |
| 3 | pass-006 | 27 table groups given correct boundaries; all hand-written claims read again. Independent sample: 5 of 129 wrong (3.9%). |
| 4 | pass-007 | Last proven boundaries applied (L019, L020); sprite meanings and counts checked in full; final audit. |

## Why no fourth redirect pass
The round 3 redirect recommended commentary corrections only and listed two optional boundary leads. Round 4 applied all of them.
Nothing in round 4 produced a new lead, so that assessment was reused. The coordinator read a further random sample of 14
commented routines (seed 55501) against their code and found no material error. This is a small sample.

## Limits
- Classification is structural evidence, not proof of execution: 53.6% of code bytes were executed, many only after RAM patches.
- Eight single $60 bytes (seven from L010, and 08:8F84) are code by static inference. 08:84D6 is the least certain (0.8), then 08:8F84 (0.85).
- About 1.2 KB of code has no known caller and 447 data bytes have no known reader. Their kind rests on form.
- The last large independent sample found 3.9% of comments wrong, before the round 4 fixes. Expect some single errors.
- Bosses, endings and most later stages were reached with RAM patches. The game was not played through by input alone.

Details: commentary/editorial-audit.md, commentary/uncertainties.md, analysis/progress.md, analysis/investigation.md,
analysis/toolkit-issues.md (one confirmed bug, one performance limit, one documentation gap; none blocked the work).
