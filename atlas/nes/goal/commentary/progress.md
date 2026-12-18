# Round 2 · pass-002 · current-source commentary complete

The [prior commentary](../analysis/round-1/commentary/progress.md) is preserved in full. Fresh baseline, state and map share SHA-256 165469cf67a918d26928dfbd6c9bd8109b0665bd156e7b066150be31ab9f2050. [Range comparison](../analysis/r2/carry.py) checked frozen sources, ROM identity and all 1,440 physical boundaries. Only two classifications changed. Carried sound reviews across identical ranges, refreshed affected summaries and anchors, and checked both control-flow neighborhoods against [pass-002 evidence](../analysis/r2/handoff.md).

[ByteBetweenSpriteBuilders](source/game.asm#L1879) preserves one data byte. [QueueCompositeSprite](source/game.asm#L1886) marks a list when it finishes with a nonzero cursor. [HideUnusedSprites](source/game.asm#L2081) uses that marker when the cursor wraps. The reflection calculation now names the tile width. [ReturnBeforeTeamNames](source/game.asm#L22745) is a static RTS skipped by both sign outcomes. Its reachability and the sprite byte's use remain open [interpretation limits](uncertainties.md).

The [listing check](../analysis/r2/listing.py) matched every review anchor and opcode boundary to physical storage. [Inventory](review.json) covers 1,166 code regions with 23,489 instructions, 241 data regions, one text and 32 image regions. All 1,802 units are reviewed. No ranges deferred. Final editorial review remains pending.

An initial rebuild caught a misplaced width comparison. Restored the addition, corrected the comparison and [verified](verification.json) all 393,232 bytes identically. Source SHA-256 8804f583bd34445810baabb90a7e79bef59693f7c919c95f1f6e7ab7f53bf995. Refreshed the [reading copy](reading-after.asm).

## Final acceptance

The [editorial review](editorial-audit.md) and [audit](audit.json) passed for source 8804f583. All 1,440 regions and 1,802 units reviewed. The fresh rebuild matched the input and the reading copy was refreshed. No pending editorial work.
