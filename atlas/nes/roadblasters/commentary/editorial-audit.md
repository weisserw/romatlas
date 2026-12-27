# Editorial acceptance on pass-002

Reviewed the [inventory](review.json) against the current source and the [final reader findings](../analysis/redirect/r02-readers/handoff.md). Preserved the earlier review of unchanged code and assets. The 500 regions span all 262,160 bytes. The 722 records represent 480 distinct units, including 220 code units. No pending ranges. Numeric suffixes describe logical indices such as shape sets, scripts and CHR pages. Checked control and memory operands, branch destinations, data boundaries, source locations and bank contexts.

- [Animation](source/game.asm#L2040) now links 22 named lists in selector order, including the transposed pair in storage. All 205 timed steps, 22 stops and seven other controls fit their lists. Corrected the claim that [ending cues](source/game.asm#L11974) necessarily coincide with the second step. Y can index a different cursor or the next array.
- [Projection](source/game.asm#L12155) separates base Y values, 31 rows of 22 deltas, row pointers and 28 pose rows. The last four [directory values](source/game.asm#L11151) run into fade code. Documented the skip over the fourth pose and the [raw size index](source/game.asm#L1889) despite gaps in frame directories.
- [Sound](source/game.asm#L3486) distinguishes masked records from the zero suffix. [DAC source words](source/game.asm#L1710) retain the anomalous value and the three crossings. No behavior patched or extra reachability claimed. See [remaining interpretation limits](uncertainties.md).

The [official audit](audit.json) checks coverage, naming and a fresh rebuild. The [link checks](../analysis/ccheck.py) compare each unit label and the expanded reading copy against source.
