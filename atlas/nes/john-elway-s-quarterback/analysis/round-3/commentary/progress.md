# Commentary progress

## Round 2 · pass-002

The [first round](../analysis/round-1/commentary/progress.md) is preserved.
Both frozen inputs changed. Prepared from the verified second map and applied
the earlier notes and symbols to the new source boundaries. The
[comparison](../analysis/c2check.py) checked all 464 inventory entries,
705 unit records and 512 distinct units against their source lines and
physical intervals. All 16,660 code and 48,891 data bytes reviewed. No
current-source readability gaps. Editorial acceptance remains pending.

[Title](source/game.asm#L2640) now separates the eight coordinate pairs,
six one-based picture offsets and alternate cursor setup. The fourth
[actor vector](source/game.asm#L2678) names the observed color handler.
The arc's last pose update accounts for the starting timer value.
[Audio](source/game.asm#L8825) now distinguishes the pattern start from
the effect offset and explains the page correction on repeat. Checked
the changed observation boundaries through the music dispatcher and
title frame. Also separated the horizontal [aim limit](source/game.asm#L6809)
from sprite hiding and used the screen height for scroll subtraction.

[Verification](verification.json) rebuilt byte-identically with SHA-256
740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e.
[Reading copy](reading-after.asm) refreshed. [One byte](uncertainties.md)
remains structurally unresolved. The c2 writer is specific to this baseline.

## Final editorial acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed for
464 entries and 747 records covering 556 distinct units. This supersedes
the pending editorial status and earlier inventory counts. Byte-identical
verification passed and the reading copy was refreshed. S01 remains
unknown. No current-source editorial gaps remain.
