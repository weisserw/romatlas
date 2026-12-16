# Pass-002 editorial review

The [preserved round-one review](../analysis/round-1/commentary/editorial-audit.md) covers the prior DMC and scheduler checks. The [comparison and inventory check](../analysis/round2-editorial.py) runs from the workspace root with no arguments. It compares both frozen baselines with their checkpoints, looks up records by physical offset and length, and checks the corresponding source and local assets. The 1,216 previous map records match in full, including labels, evidence and execution views. The generated listing adds comments only. The new source keeps the fresh map, image and layout and carries forward the verified assembly with five updated comments.

## Boundary decisions

The [road](source/game.asm#L7603), [interior](source/game.asm#L11947) and [arena](source/game.asm#L20007) hooks follow the return from each quadrant update. The fourth [boundary](source/game.asm#L20725) separates the engine restart from DmcRanges. Checked the preceding exits and following entry addresses against the [prior review](../analysis/redirect/r001-contracts/review.md). No target, sample pointer, bank assignment or dependent symbol moved. Each one-byte slice now states its physical bank and Manual Data status. The source explains why a spare return remains possible. None has an established independent routine or field to name.

## Inventory and corrections

The scaffold partitions all 262,160 bytes across 1,220 reviewed regions. Its 1,694 reviewed unit segments cover all 31,238 code bytes and every identified structure. Only 14 padding spans and four isolated bytes have no units. Checked code labels, physical banks, effective CPU views, CHR groups and all source references. Corrected 492 unit references that landed on the blank line just before their explanations. Each now opens on the comment directly above the corresponding named routine. No source lines moved.

Scanned for generated region names, stale unclassified claims, raw transfer targets, numeric address operands with explicit widths and unfinished editorial markers. No outstanding matches. The [remaining interpretation limits](uncertainties.md) include asset boundaries, reused scratch fields and the four manual assignments. All source ranges are reviewed. See the [strict audit](audit.json), [verification](verification.json) and [reading copy](reading-after.asm).
