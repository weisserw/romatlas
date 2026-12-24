# Commentary uncertainties

R1-C1 was accepted as Static at physical $16E4B–$16E4D, CPU $AE3B in [10,11,14,15]. [JumpToMotionTail](source/game.asm#L17900) preserves X and the return stack and reaches the same motion exit as the nonzero frame-mask branch. Both mask outcomes bypass the jump. Its classification does not establish actual entry. See the [investigation](../analysis/investigation.md) and [previous question](../analysis/round-1/commentary/uncertainties.md).

The descriptions use local mechanical names. Specific enemy identities, disguise versus other timed palette changes, some hazard and encounter meanings, exact parameter partitions of mixed record banks and which CHR pages belong to which scene remain tentative. The same scratch bytes can serve as menu, puzzle or actor state in different modes. A table alias describes its reader and indexed base, without implying that the complete interval is used as one table. A name in a static handler does not establish a natural route.
