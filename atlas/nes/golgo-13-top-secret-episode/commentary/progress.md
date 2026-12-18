# Commentary progress (round 4, final acceptance): finished

Source baseline: checkpoint pass-002, 1,676 regions, all 262,160 bytes classified, unchanged since round 2. Earlier commentary is kept in analysis/round-1/, round-2/ and round-3/.

Edit names and comments in commentary/annotations/ (g.txt shared names, b0-b7.txt banks, chr.txt, hdr.txt, intro.md), then run
`python3 analysis/tools/cm_apply.py write`, `python3 analysis/tools/cm_finish.py`, and commentary.py verify, read and audit.
`write` rebuilds source/game.asm, source/symbols.inc and review.json, so hand edits in source/ are lost.
`python3 analysis/tools/cm_review.py BANK START END` shows comments, named code and table bytes side by side; `cm_xref.py` lists the uses of RAM symbols; `cm_fix.py` applies and logs corrections.

## Reading so far
| Round | Scope |
|---|---|
| 2 | All 1,160 code regions read for accuracy; tables by format and sample |
| 3 | Banks 1 to 6 corrected over their whole range (notes on the exact ranges are lost), bank 7 read in full |
| 3, redirect | Independent sample of 170 regions: 4 errors, corrected in round 4 |
| 4 | The known corrections and the hits of four scripts; not another full reread |

## Measured accuracy
Measured on the round 3 build: 3 of 100 code regions of 20 bytes or more had an error (95% interval 1.0 to 8.5%), 1 of 100 a wrong fact; shorter code 0 of 30; data 1 of 40. The corrections of round 4 were made after that and not sampled again. Some errors must be expected to remain in regions no sample covered.

Round 4 corrections: 18 rows in analysis/evidence/r04-comment-fixes.tsv, plus three entries of uncertainties.md.
Remaining for this phase: nothing. Open meanings are in uncertainties.md.
