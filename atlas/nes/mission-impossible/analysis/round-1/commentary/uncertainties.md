# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### R1 question C1 for redirect
Physical $16E4B..4D in [10,11,14,15] fits JMP $AE50. Compare the two paths through the shared $AE3E helper and search the movement handlers for equivalent short and long exits. Do the target and register contracts distinguish a skipped jump from coincidental data? See [investigation](../analysis/investigation.md).

The paired attack and movement names are mechanical. At [ConditionalActor](source/game.asm#L17844) the low bits of the slot option set the pose. Type $52 initializes that pose, selects a pattern and indexes the second group of masks by the high nibble. A zero intersection with the staggered frame counter reaches the paired attack entry. A nonzero result reaches [FinishTimedActor](source/game.asm#L17911), the same tail used by the neighboring caller. Neither branch enters [the three-byte gap](source/game.asm#L17883). The first mask group likewise gates an action or returns through pose setup. The skipped bytes would transfer to that second shared tail. Test the structural significance of this convergence independently of natural selection.

The descriptions use local mechanical names. Specific enemy identities, disguise versus other timed palette changes, some hazard and encounter meanings, exact parameter partitions of mixed record banks and which CHR pages belong to which scene remain tentative. The same scratch bytes can serve as menu, puzzle or actor state in different modes. A table alias describes its reader and indexed base, without implying that the complete interval is used as one table. A name in a static handler does not establish a natural route.
