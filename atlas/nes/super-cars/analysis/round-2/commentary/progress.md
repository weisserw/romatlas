# Commentary progress · round 2

The pass-002 map and state both changed from the frozen round 1 baseline. Preserved [all prior commentary](../analysis/round-1/commentary/) before preparing the new baseline. The [transfer](../analysis/commentary-2/carry.py) checked physical bounds, map records including views and evidence, generated assembly differences, layout and local image. Only four former unknown intervals changed. Rebased source references and retained valid review credit, updating affected explanations after checking [contracts](../analysis/pass2/review.md), adjacent control flow, consumers and the fixed bank aliases.

All 670 [inventory entries](review.json) are reviewed. The 594 code regions contain 25,055 bytes in 11,623 instructions. Another 75 regions cover 106,031 non-code bytes. The inventory has 209 distinct code units and 75 non-code units. Checked all source references, physical continuity and code unit contexts. Current-source readability has no deferred ranges. Classification covers 131,086 of 131,088 bytes. [Monitor prefix](uncertainties.md) remains unknown and explained. Final editorial audit passed.

## Reading checks

Compared the [reading copy](reading-after.asm) with the [assembly](source/game.asm), which starts two lines earlier. Reviewed long stretches including repeated PPU output, audio division, gauge replay and movement. The following links use assembly lines.

- [Menu transfer](source/game.asm#L2433) and [refund](source/game.asm#L3502) explain how each jump bypasses its spare return. Compare [the monitor branch](source/game.asm#L18606).
- [Direction comparison](source/game.asm#L7704) shows how equal low bytes can cancel opposed motion. [Road rollback](source/game.asm#L7986) restores seven fields and returns before SetTravelAndClearImpact. [Saved travel](source/game.asm#L11989) is a separate eighth field.
- [Fine Y carry](source/game.asm#L12041) advances a tile and masks the pixel remainder. Both paths skip SpareDownScrollReturn. [Fine X](source/game.asm#L12122) returns directly. Dedicated mask names distinguish pixel arithmetic from direction tests.
- [Layer tests](source/game.asm#L8093) have different upper bounds. [Gauge redraw](source/game.asm#L14590) replays each counter with its own offset. [Menu](source/game.asm#L6224) and [race](source/game.asm#L9567) pitch divisions explain the ninth remainder bit. [Stripe miss](source/game.asm#L15344) enters [static BIT](source/game.asm#L15440) as an observed immediate load.

The round 2 handoff rebuilt byte-identically across all 131,088 bytes. Pre-audit assembly SHA-256 0ab9ee2497dee16be28382e34c9122a52b958b1489cadb1048191199f7461a62. Refreshed reading-after.asm and rechecked the travel operand, scroll mask, stripe and prefix there.

## Final editorial review

[Editorial acceptance](editorial-audit.md) passed after the [terminal review](../analysis/redirect/r2-prefix/review.md). Clarified the monitor stack, record length, bank selection and common input state. The [audit](audit.json) refreshed the reading copy and [verified](verification.json) assembly SHA-256 b786af9d9d349b633fb5709a763f69f224a5e4943ce1f2c4a320230cbcbbe7a6. Classification remains incomplete at $1FD90–91.
