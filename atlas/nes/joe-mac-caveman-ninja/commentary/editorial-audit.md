# Pass-002 editorial acceptance

The [redirect handoff](../analysis/progress.md) left the map, state and supporting evidence unchanged. Both frozen inputs still match. The [inventory](review.json) retains the [earlier review](../analysis/round-1/commentary/editorial-audit.md) on unchanged ranges. The two new single-byte records each keep their own physical ranges and source references.

- Checked [SpawnExitObject](source/game.asm#L13701) against the odd-phase test, shifted index, mapper context and position updates. Linked ExitHeights to StageHeights in bank 12. Replaced the slot number and repeated byte offsets with ExitSlot and its product with SlotStride. Named the movement and pose branches by their effects. Both vacancy tests must match before movement stops. The [extra byte](source/game.asm#L13780) stays outside the five heights.
- Checked [StartSample](source/game.asm#L10263) and [SampleData](source/game.asm#L15105) against the [directory review](../analysis/redirect/r1/review.md). The effect ends at $CFB0 inclusive. The next twelve bytes stay with the bit runs, and the thirteenth has a separate note. Neither playback nor control flow establishes its role.
- The [two Manual Data exceptions](uncertainties.md) reflect user authorization. No new evidence identifies either byte as data or a return. All source locations remain stable. No editorial work deferred.

The [strict audit](audit.json) passed 749 regions and 895 unit fragments. The [rebuild](verification.json) matched all 262160 input bytes. The refreshed [reading copy](reading-after.asm) matches game.asm after excluding its generated wrappers.
