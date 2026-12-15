# Commentary uncertainties · pass-002

[VerticalStepTailReturn](source/game.asm#L2005), [DefeatTailReturn](source/game.asm#L6703)
and [PatrolTailReturn](source/game.asm#L7972) are static short exits. The
[comparison](../analysis/redirect/r1-tail/handoff.md) supports their structure.
No selector or execution has been demonstrated. Each would need the caller's
return address on the stack. The preceding jump consumes no stack space and
its target returns to the outer caller. No new structural question arose.

Room descriptors, the paired message planes and actor state dispatch were
checked against their indexed consumers. Broad map and graphics blocks
preserve physical storage. Exact room boundaries, CHR page usage, clip
boundaries and all animation substreams are not recovered. Names for actor
roles, spell effects, resources and story events describe the local behavior
seen in code. Their precise in-game terminology is uncertain. The compact
arrays for actor limits are overlaid with defeat timers and related fields.
Similarly, the board, shop and inventory share temporary locations. A name
on an indexed base identifies its use there rather than every possible alias.
The ending and later-area trace observations retain the artificial-state
limitations recorded in the investigation.
