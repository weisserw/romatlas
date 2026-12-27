# Final editorial review · pass-003

All 919 regions and 1,331 fragments of 759 named units retain reviewed status. The assembly walk checked instruction sizes, binary offsets, named unit introductions and source references across 262,160 bytes. Reused [prior checks](progress.md) for unchanged material. No deferred source ranges.

* Inspected definitions and suffixes. The numbered names are CHR page indices. Direct memory operands use symbols. The three actor engines now share names for class comparisons, protected actors, active and reserving states, armor thresholds and blast radius. Kind numbers can have different meanings by mission.
* Checked [collision branches](source/game.asm#L998), including edge equality and overflow, against [leader damage](source/game.asm#L1077) and the Airport observation. Grenade expenditure alone establishes no hit. The 30-point gate clears and resets the counter on success.
* Applied [drawing and strip tests](../analysis/redirect/r3-bounds/handoff.md). The shorter Jungle lists account for every tuple. Airport and Dump still admit multiple readings. The two scenery tails remain separate from selected definitions. Retained the [specific uncertainties](uncertainties.md) and physical identities.

[Audit](audit.json) covers the inventory, naming checks and fresh rebuild. [Reading copy](reading-after.asm) contains the current assembly and local binary references.
