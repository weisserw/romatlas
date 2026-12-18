# Handoff: round 2 redirect (r2-review)

ROM classification: unchanged, 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Proposed byte or boundary changes: none.

Input: generated/pass-002 and commentary/source. Evidence: [redirect/r2-review/notes.md](redirect/r2-review/notes.md).

## Recommendation

1. **Commentary correction: yes, one short pass.** Apply D01-D18 from [corrections.json](redirect/r2-review/corrections.json) (lead L12), rebuild, compare bytes, run the audit.
2. **Map: no change needed.** Eight object labels and two routine or table labels repeat the wrong motion words (lead L14). This is optional and changes labels only.
3. **Another research round: not justified.** No avenue is left that has a method and a likely result.

## Material errors

| Item | Wrong | Right |
|---|---|---|
| D01 StepTrappedCircle, TrappedCircle, CatchCircle | circle | zigzag |
| D02 object 24 | cloud drifting along a wave | bobs in place |
| D03 object 21 | drifts in a wave, slow | bobs in place |
| D04 object 2C | flies in a wave, slow | hovers in place |
| D05 objects 1F and 20 | one is faster | same speed, different wave height |
| D06 object 50 | fairy circles the player | stays at a fixed place beside him |

Rates: 1 of 72 sampled routines (1.4%), 0 of 25 sampled objects, 0 of 30 sampled tables. The five object errors came from comparing all other descriptions with their scripts.

## Open, and why it is not worth a round

| Question | Reason |
|---|---|
| Identity of 28, 2E, 38 | Motion and pictures seen; only a manual or the authors could name them |
| PRG checksum 43E7 | Rejected in round 1, nothing new |
| Records without a located reader, 00 and A3-A7, uncalled routines | Searched again by address, no reference; class is not in doubt |
| Debug menu route | Rejected in round 1 with a complete list of writers |
| Comments outside the sample | Routines outside the two reading sets had no second read. From the sample, perhaps 1 or 2 in 100 have a material error. A full second read is possible but is editing, not research |

No toolkit issues found. scratch/ was not cleaned.
