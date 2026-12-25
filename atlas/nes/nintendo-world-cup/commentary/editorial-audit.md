# Pass 002 final editorial acceptance

Reused the existing reviews and checked the complete inventory with [check2.py](../analysis/check2.py). All 1,253 regions and 1,738 unit records are reviewed. Records repeated across boundaries agree. The 1,197 distinct units comprise 1,042 routines covering all 42,752 code bytes and 155 named structures. Source locations resolve and no pending ranges remain.

* Applied [R2](../analysis/redirect/r2/result.md) at [DescendingRowOffsets](source/game.asm#L23390). The 60 high and 60 low bytes encode two sets of 30 descending row starts. A nametable use is plausible. No specific reader established.
* Checked numeric definitions and branch naming. No address suffixes found. Retained slot counts, mask values, pair and page ordinals. Shared destinations now describe their operation instead of assuming that every caller tested the same condition. For example [CopyAttributeSpan](source/game.asm#L23340) serves both 16 and 32 byte spans.
* Checked short helper summaries against operands. [Panel](source/game.asm#L8955) and [scene](source/game.asm#L28193) helpers clear the sprite bit in the shadow. Updated labels, references and comments. Clarified control selection, sound updates, transfer publishing, raster switching and the stacked upload return. Removed the unused duplicate sprite directory alias.
* Rechecked [limits](uncertainties.md) against R2. The alternate TAY, bank-dependent entry and interrupt mismatch retain distinct evidence limits. No new structural findings.

The configured [audit](audit.json) passed with a [byte-identical rebuild](verification.json) and [refreshed reading copy](reading-after.asm). Source SHA-256 3156b9af26782857b070e429a149132f4fe54b68ccbd901f9a195e6958980622. No toolkit issue found.
