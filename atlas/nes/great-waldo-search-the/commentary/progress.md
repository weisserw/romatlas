# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary handoff

Reviewed the complete 262,160-byte scaffold in [review.json](review.json), all 259 regions and 340 units including 211 code units. Coverage includes all sixteen physical PRG banks, every reset copy and all 32 CHR pages. The existing classification has 12,800 code bytes, 249,360 other bytes and no unknown bytes. No deferred source ranges. No structural or gameplay state changes.

[Buildable source](source/game.asm) and [symbols](source/symbols.inc) explain the banked audio stream and voice allocator, timed HUD split, scene and object loading, orb navigation, search and carpet collision tests, decimal awards, controller demo, interrupt modes and asset layouts. The [event rows](source/game.asm#L510), [object expansion](source/game.asm#L5333), [stripe builder](source/game.asm#L5732), [sprite clipping](source/game.asm#L7182) and [NMI dispatch](source/game.asm#L8026) illustrate the level of detail. The saved timeout and victory scenarios corrected provisional result names. [Uncertainties and bounded checks](uncertainties.md) cover unused program indices, loose command bounds, caller and playback limits. No structural reclassification proposed.

The initial edit, follow-up table splits and final symbol corrections each rebuilt byte-identically. [Latest verification](verification.json) matches input SHA-256 2793d16f88a659aed528a46b81875a38e61865a4b530a72b67796623f1b1b613. [Reading copy](reading-after.asm) refreshed after verification. Checked every unit's source line against its label or binary directive, physical containment, complete code-unit spans and 6,046 instructions with no raw numeric memory or branch operands. Frozen state and map match the workspace SHA-256 55b07c5cb75aeb22aa0f3b99fc8e7e12d8ea1a46bad3d30988c4705c84c871d7. Editorial acceptance remains pending for the coordinator. No toolkit issues found. [Report](../analysis/toolkit-issues.md).

## Final editorial acceptance · pass-001

[Editorial review](editorial-audit.md) incorporated [redirect findings](../analysis/redirect/r1-pass001/handoff.md) and corrected the HUD read alias, menu and screen names, title layout, audio bounds and palette descriptions. Two additional units identify the orb palettes and following HUD and realm frames. Every source reference was refreshed. The [audit](audit.json) passed for 259 regions and 342 units. The final rebuild matched the input SHA-256 exactly and refreshed the [reading copy](reading-after.asm). No deferred ranges or structural changes. [Interpretation limits](uncertainties.md) remain documented. No toolkit issues found.
