# Final editorial audit (2026-12-15)

Baseline pass-003: 393232 of 393232 bytes classified, 2,896 regions.

## Accuracy
- All 760 routines of banks 6-15 and all 24 RAM overlays were read against their instructions. 118 routines and 3 overlays had a wrong statement; all were corrected (analysis/reading-pass.md).
- Before that reading, a fresh reader found 7 wrong routines in a random sample of 64. After it, a second sample with another seed found 2 in 64 (95% interval 1-11%). Both were corrected. The intervals of the two samples overlap, so the improvement is likely but not proven.
- Expect a few wrong details to remain. Names were never found wrong in the two samples.
- The raster lines stated in bank 15 were compared with emulator runs in 24 split modes. One value was off by one and was corrected (analysis/redirect/r3-b/report.md).

## Consistency
- 4,065 code and data labels written, none generated. Every region header has a text.
- Names in comments without a symbol are names of objects, scenes and songs.

## Limits
- 1,923 data regions, as counted before the reading pass, have names and notes made by script. A sample of 20 showed no wrong statement.
- 198 stretches of 20 or more instructions, counted before the reading pass, have no comment inside; mostly unrolled copies and short labelled steps.
- Pictures were not compared with their names, and nobody listened to the sounds.
- Overlay code in the CHR stream is mapped as Data, because the toolkit has no code view for it. Its instructions are listed in comments.
- Open meanings: commentary/uncertainties.md.
