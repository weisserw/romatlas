# Pass 002 · final editorial review

The frozen baseline and phase state still match the current export and internal state. Retained the [round one review](../analysis/round-1/commentary/progress.md) and [round two checks](progress.md#reading-checks) on unchanged ranges. Checked the partition, verified all 1,574 unit names against the cited labels and confirmed contiguous extents within the classified inventory. No source work remains pending.

## Contact correction

The prior contact comment incorrectly linked the full swing pose to the lateral band. On page three with PRG banks [6, 7, 14, 15], [frame two](source/game.asm#L10654) tests a held or released swing. [The overlap check](source/game.asm#L9916) selects 12 or eight vertical positions respectively. Rechecking every pair of unsigned X bytes for both stances gave indices 0 through 15. The two [direction windows](source/game.asm#L9993) share 13 bytes, admit only values 0 through 2 and exclude file byte 50715.

At [pose selection](source/game.asm#L9963) the accumulator initially holds zero for the normal stance or the band for the flipped stance. Loading ShortSwing replaces either value. A released swing branches directly to pose one. Held swings compare zero with three and select pose zero before the comparison with six. [Vertical resolution](source/game.asm#L10003) restores pose one below 11 pixels or for a zero cell. Otherwise the pose survives and the accepted hit enters state two. [Normal play](source/game.asm#L10084) uses the saved band to select an eight-direction row. The [overlay](source/game.asm#L10835) uses the pose as a 28-byte stride. Updated these explanations and related summaries in place, retaining existing line links.

## Scope

The [four residuals](uncertainties.md) remain explained and unknown after the [last comparison](../analysis/redirect/r2-exits/handoff.md). No change to evidence, classification, execution claims or bank contexts. The [audit report](audit.json) records inventory checks and fresh byte verification. Editorial acceptance covers the maintained source, with whole-ROM classification still incomplete.
