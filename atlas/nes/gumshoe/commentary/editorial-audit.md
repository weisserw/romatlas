# Gumshoe editorial review — pass-002

Compared both frozen inputs with pass-001. The only added region is the one-byte Manual designation and the next ID advanced. The generated assembly differs only by comments at that boundary. The image and linker layout match. Reconciled the reviewed listing against its prior audit hash and each inventory record against the fresh scaffold by physical extent, kind, identity and evidence. The 608 unchanged regions retain their reviews, including the demo dispatch guard and DMC overlap corrections.

Checked [the demo transition](source/game.asm#L32042) against the [prior investigation](../analysis/redirect/r1-883d/review.md). The index mask excludes the intervening byte, and the call targets the initialization code beyond it. Renamed the local marker to G3UnresolvedByteAfterRequests so its name implies no table membership. The map remains unlabeled there. The revised [boundary note](source/game.asm#L32070) records the manual decision and possible RTS without shifting any later references.

Checked the full partition, unit bounds, comment locations, label definitions and symbolic operands. No classified ranges remain pending. The [remaining uncertainties](uncertainties.md) concern interpretation and gameplay coverage. The manual exception adds no execution evidence.
