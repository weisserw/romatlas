# Final editorial review · pass-002

The [inventory](review.json) follows the current map over all 131,088 bytes. The [prior review](../analysis/round-1/commentary/editorial-audit.md) remains applicable to unchanged ranges. The 16 intervals without separate units are explained fill. All 1,697 unit records have labels in the reading copy. The symbol scan found no numeric address suffixes or direct numeric memory references.

## Boundary checks

The user authorized generic Data with Manual provenance and zero structural confidence for exactly `[[6491,1],[81272,1],[115596,1],[119416,1]]` in physical decimal offset and length pairs. Each $60 could be a spare byte or an empty return. The [source notes](uncertainties.md) retain the limits of the [evidence](../analysis/redirect/r1-boundaries/review.md).

* [Crew selection](source/game.asm#L1366) scales the index by eight and steps past the count. The last three transport records end before AfterCrewLists.
* [OpenGrid](source/game.asm#L8324) installs GridObjectBase. [Projection](reading-after.asm#L10447) halves and inverts near depths, saves the displacement sign across multiplication and centers the result. The final lookahead crosses into ResetViewMotion with zero scale. The read establishes no field there.
* [VBlank dispatch](source/game.asm#L15534) either jumps directly or saves the page and restores it after the callback. Neither path falls through into BetweenScreenGates.
* [Pause rendering](reading-after.asm#L19409) directs bridge and grid text to the background queue. Other modes emit six sprites. FinishPauseSprites resumes partway through U. The packet writer publishes QueueTail and returns before AfterPauseLabel.

## Additional checks

The [packed decoder](reading-after.asm#L18646) explains prefix suppression, compressed input endpoints, audio servicing, token class dispatch and the adjacent output origin on later planes. [Password handling](reading-after.asm#L15826) distinguishes rank selection from the two special cases and restores track state on exhaustion. [Matrix drawing](reading-after.asm#L17616) explains how transparent cells advance the source without spending sprite slots. No outstanding editorial repairs identified. See the [strict audit](audit.json) and [rebuild](verification.json) for independent mechanical checks.
