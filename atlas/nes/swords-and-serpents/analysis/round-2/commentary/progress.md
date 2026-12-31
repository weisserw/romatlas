# C2 completed against pass-002

[Round 1](../analysis/round-1/commentary/progress.md) is preserved in full. Both frozen map comparisons showed only labels or evidence changed in eleven data regions. [Carry checks](../analysis/c2/carry.py) matched physical boundaries, identities, execution views and generated assembly apart from labels. Rechecked all eleven interpretations against [D2](../analysis/d2/revise.py) and their consumers. Retained unaffected work and updated source locations. [Inventory](review.json) covers 494 reviewed entries and 653 units across 30,296 code bytes, 100,791 other classified bytes and one explained unknown. No deferred readability ranges. Editorial acceptance remains pending.

In [game.asm](source/game.asm), the [reading copy](reading-after.asm) adds two lines. Representative checks after the full inventory and long routine scan

- PersistentLocations at 1051 and the scans at 20630 and 20718 show how the byte ordinal wraps independently of the pointer and selects a bit in CompletedEvents. BitMasks at 12686 also serves the spell knowledge check at 18276.
- TestGate at 6850 matches four fields and checks the fifth against shared flags. UseItem_Dispatch at 7643 jumps through the final word of a matching action. The counted dialog follows the sentinel at ItemActions, line 7663.
- FloorStock at 8560 and FieldSpellVectors at 8865 identify the adjoining funds and hazard dialogs. RollLoot_Choose at 9176 shows why the accepted draw leaves carry clear for skipping the header. DieSides at 18013 and RollDice at 18209 explain input limits, rejection and eight-bit totals.
- Added stage notes for resume selection, name formatting, acknowledgment, wall rotation and palette submission. Preserved C1 explanations including RenderMap at 6916, BuildSpriteFrame at 13392 and CheckFloorEvents at 19629.

Fresh [verification](verification.json) passed byte-for-byte for SHA-256 99f939e6f62a4b89cff8449dc68e8b2861bdc3e7edfab2dd47fc23b2e8547fbb. Refreshed the reading copy and inspected the amended paths. [Remaining limits](uncertainties.md) include file $1AA03. No new classification leads.

## Final acceptance

The pending C2 editorial status above is superseded by the [editorial review](editorial-audit.md) and [successful audit](audit.json). Fresh verified rebuild and reading copy match pass-002 source. Classification remains incomplete.
