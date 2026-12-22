# Pass-004 editorial acceptance

The [official audit](audit.json) accepted 949 regions and 1,537 units. Every region source location matches its kind and half-open physical range. Prior [review credit](review.json) stands for unchanged material. The four [unknown ranges](uncertainties.md) have explicit alternatives and separate neighboring entries. The [redirect conclusion](../analysis/redirect/r4/handoff.md) still holds. Five bytes remain unclassified.

## Checks and edits

* Scanned symbol definitions for embedded addresses and suffixes. No address-derived name found. Repeated row, CHR and reset descriptions identify independently stored blocks. Numeric transfers in the surviving fragments retain their uncertain destinations.
* [ReadMapCell](source/game.asm#L17065) now subtracts the same SecondAreaGroup constant used by the bank selection test. [ApplyChanges](source/game.asm#L17154) uses MapLayerBits and ChangeRecordSize. The run flag has already been removed. The first enabled match ends the search, and the final list terminator excludes the possible return byte.
* MapAndSpriteBank identifies MMC1 selection 2 for cell graphics, change lists and scene graphics. [SceneSprites](source/game.asm#L18829) indexes the fixed panel list separately. [EmitSpriteGrid](source/game.asm#L16118) restores the list index. Its shared RAM names gridWidth and gridColumnsLeft now distinguish saved width from the countdown reloaded for each row.
* [TriplePulse](source/game.asm#L4102) calls twice before falling through to the single entry. The routine and inventory agree. No change to reachability or bank evidence.

The audit rebuilt a [byte-identical ROM](verification.json) and refreshed the [reading copy](reading-after.asm). The local linked image also matched input/game.nes by direct comparison. Free disk 22 GiB, scratch 4 KiB. No new toolkit issue.
