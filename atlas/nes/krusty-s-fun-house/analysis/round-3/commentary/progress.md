# Round 3 commentary · pass-003

The map and state both changed. Preserved [round 2](../analysis/round-2/commentary/) and prepared a fresh baseline. Generated assembly differs only in the data marker before physical 99287. The remaining 1,376 regions match by identity, range, kind, views and evidence. Checked all 949 unit names against source locations, review status and summaries, and scanned symbols and numeric addresses. Numeric BIT operands retain their alternate entries.

All 1,377 entries reviewed. [Source](source/game.asm) lines 8901–8907 and 13387–13403 now explain the isolated data byte, R6 save and PRG22 return. Existing names retained. The pass covers 34,121 code and 359,107 data bytes including images and text. No readability work deferred. [Four unknowns and unresolved meanings](uncertainties.md) remain. Editorial audit pending.

[Fresh rebuild](verification.json) matched all 393,232 bytes. Refreshed the [reading copy](reading-after.asm).

## Final acceptance

[Editorial review](editorial-audit.md) completed after redirect. Corrected the camera comparison and clarified branch conditions, state transitions and attribute wrapping without moving source lines. The [audit](audit.json) passed for 1,377 regions and 1,518 records including 569 continuations. It refreshed the reading copy and verified all 393,232 bytes. No deferred commentary ranges. Four bytes remain unclassified.
