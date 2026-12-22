# Pass-004 redirect handoff

[C9](../analysis/round-3/commentary/uncertainties.md) and [prior review](../analysis/redirect/r3/handoff.md) still apply. The six corrected data records resolve the sprite and area list consumers. They supply no new entry or independent packing rule for the [remaining bytes](../analysis/r4/unknown.txt).

* [03FFA–03FFB](source/game.asm#L1640) could initialize Y or hold spare data before the separate reset remnant. No consumer connects Y to that copy.
* [0ADA1](source/game.asm#L2576) could be a return or spare data. The last area change list already ends at the preceding terminator and the carry path skips this byte.
* [1C1AE](source/game.asm#L13920) and [1F71C](source/game.asm#L23249) still admit returns or spare data. The event handlers and IRQ vector have separate destinations.

An independent caller with a matching stack contract or a packing rule predicting these boundaries could distinguish the alternatives. No new test emerged from the handler review. Numeric transfers remain in fragmentary code where the surviving local destinations conflict or are missing. The origins of those fragments, exact cue meanings and natural selector coverage remain open.
