# Round 3 commentary · pass-003

Current-source readability complete. Map and state both changed. Preserved the [whole pass-002 phase](../analysis/round-3/commentary/) before preparation. Both frozen comparisons match the current files with SHA256 8d1327a805297134362b41b80fd764c514f16978d5b92d9adb20414833bac137.

[Carry checks](../analysis/r3/carry.py) matched 616 entries by physical interval, kind, evidence and views. Rechecked region 598 and integrated 612–615. Verified all 35,177 instruction starts against the ROM decoder, all code unit contexts against their views, and all label locations. The [inventory](review.json) covers 621 entries and 2,208 reviewed units. Code 75,671 bytes, Data 186,318, Text 152 and Unknown 19 across nine explained intervals. No readability ranges deferred.

[Scene cursor](source/game.asm#L6411) and [message cursor](source/game.asm#L10909) distinguish a count in Y from a final index. Named window dimensions and the noise stream pointer. [Timed screen pairs](source/game.asm#L35138) now connect to the [four-column tile layout](source/game.asm#L21611) via service $16. Documented the repeated [cursor ending](source/game.asm#L47800), clipped initializer and shifted sound path. See [limitations](uncertainties.md).

[Fresh verification](../analysis/r3/commentary-verified.log) returned byte_identical true for input SHA256 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a and game.asm SHA256 167479279b078341d87965bf3b944dde457d77d08244304f5b17addfa169c234. Refreshed [reading copy](reading-after.asm) afterward. No new toolkit issues. Whole-ROM classification and final editorial acceptance remain open. No final audit.

## Final editorial acceptance

The preceding verification records the pre-audit handoff. [Final editorial review](editorial-audit.md) and [audit](audit.json) passed on the revised source with a fresh byte-identical rebuild and refreshed reading copy. All 621 entries and 2,208 units reviewed. No pending editorial work. Structural classification remains incomplete with 19 Unknown bytes.
