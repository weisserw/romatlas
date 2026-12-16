# Final editorial review of pass-001

The [source](source/game.asm) and [inventory](review.json) cover the 16-byte header, both fixed 8 KiB PRG banks and all 8 KiB of CHR. The 394 physical units partition 24,592 bytes across 50 unchanged regions. Each source reference was checked against its label and physical offset, including data slices and the PRG bank crossing. The frozen map and state match the current pass.

## Findings addressed

* [The controller replay](../analysis/redirect/r1-roster/result.md) confirmed the solo shortcut. TestRoundShortcut now describes the edge requirement and independent arena state. The roster scan has its own second-loop tail, separate from SetBoutClock. Clock thresholds, pad masks, computer directions and hold or drain comparisons use consistent constants.
* Powered scripts for IDs three and five explain all three requests for pose seven. The other six pages use that position for paired eight-byte tables. DrawSecondTeam selects the human side on solo loss, offsetting both tiles and attributes by twelve poses. The final layout ends at file byte $3FFF. Related stream, routine and page summaries now reflect those uses.
* The [control check](../analysis/redirect/r1-roster/check.py) found 5,255 instruction starts spanning 10,638 bytes and resolved 1,105 direct transfers plus all checked dispatch and hardware vectors. The final source uses 836 labels. Direct memory operands use symbols, and simple arithmetic literals and individual display values remain numeric.

[Open meanings](uncertainties.md) include independent helper callers, the producer of selector six, natural reachability of individual poses and the purpose of two uniform fragments. These limits are documented alongside the relevant routines and data. No editorial ranges remain pending. The [audit report](audit.json) records the fresh rebuild and inventory result.
