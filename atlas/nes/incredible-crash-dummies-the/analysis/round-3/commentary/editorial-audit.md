# Final editorial acceptance of pass-003

The map and state match both frozen baselines byte for byte. Reused round 3 reviews and checked the full partition, every unit label against the source line and overlap with its region. The [audit](audit.json) covers 393,232 bytes across 1,471 regions. There are 894 distinct named units and 1,703 records counting units carried across boundaries. No pending review or deferred readability work.

* Checked definitions including suffixes. The remaining numbers identify channels, scenes, text entries and CHR slices. Renamed branch targets by slot rejection, frame parity, screen band, edge clamp bypass or terrain bypass. Named bank values in the MMC3 selectors. The only literal direct calls remain the [uncertain alternate turn switch](source/game.asm#L15870).
* Added 68 entry notes and updated the corresponding summaries. The [voice mask](source/game.asm#L3075) excludes the pulse effect, so the [wait](source/game.asm#L10806) can finish with that effect still active. The [palette count](source/game.asm#L6767) starts one below the total. Both loops decrement it on underflow. The [hit reaction](source/game.asm#L15292) compares two unequal constants, while separate callers can reach the loss routine.
* Checked the overlapping noise paths, fixed jump table, vector boundary and CHR layout. Explained the tile format once and identified subsequent slices by physical tile order. Prior [uncertainties](uncertainties.md) remain, including artificial override execution and unspecified resource boundaries.
* The [placement comparison](../analysis/redirect/r3-placement/report.md) leaves four isolated $60 bytes unresolved. The neighboring $A8 has no established consumer. No classification changes.

Final audit rebuilt the image byte-identically and refreshed the [reading copy](reading-after.asm). Structural classification remains incomplete at 393,228 classified bytes.
