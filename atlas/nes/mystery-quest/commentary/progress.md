# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 completed on pass-002

Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparing the new baseline. Compared both frozen maps with state and export, checked the single Manual insertion against the [handoff](../analysis/fallback.md) and compared generated listings. All 532 physical boundaries match across [0,65552). The only changed range is [15087,15088). Reused the reviewed listing with current assets and retained review for unchanged dependencies. Rechecked all region markers and 1007 unit records. Advanced 522 references from blank lines to the following comment or source line.

All entries and units reviewed, no deferred source. Branch destinations are symbolic. Numeric suffixes identify phase moduli and CHR banks. Kept existing names including RunColumnTransfer and SelectSecondHalf, clarified the attribute reset and second tile destination. Lines 9956–9960 explain the Manual byte and why no fifth word follows. RTS versus literal and reachability remain open alongside [other limitations](uncertainties.md).

Fresh [verification](verification.json) byte-identical, ROM SHA-256 36dc0c95e7330728476d4a5b41bce76d813e3293e4612fcbb19c0ae3136a6968. [Reading copy](reading-after.asm) refreshed. Editorial acceptance pending.

## Round 2 final editorial acceptance

The strict [audit](audit.json) passed on pass-002 with 532 regions and 1,007 units. The units cover the entire file and every source reference resolves to a nonblank line. Rechecked the changed column dispatch and downstream tile and attribute behavior, retained the earlier review of unchanged source and verified numeric suffixes. The [reading copy](reading-after.asm) includes the [Manual exception](../analysis/fallback.md). The [fresh rebuild](verification.json) matched every byte. No editorial work remains.
