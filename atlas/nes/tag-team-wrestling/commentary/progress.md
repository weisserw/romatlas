# Commentary progress

## Round 2 • pass-002

Preserved the [previous commentary](../analysis/round-1/commentary/) before preparing the new baseline. The generated assembly changed only at physical [$8002,$8003). Reconciled the entire [inventory](review.json) by physical boundaries, kind and phase-1 metadata. Carried over 350 matching entries and reviewed the replacement for the single-byte gap. All 351 entries and 376 units covering [$0000,$A010) are reviewed. No deferred ranges.

At [UnresolvedByteBeforeVectors](source/game.asm#L14167) the manual Data designation records the user's decision. $40 could still be an independent RTI or start the trailer. Reviewed the preceding return, adjacent trailer and hardware vectors together. [Remaining uncertainties](uncertainties.md) include the sprite tail and exact move names. No new lead or evidence.

Checked long stretches in the [reading copy](reading-after.asm) and clarified palette pair indexing, reversed landing displacement, edge walking and return poses. Representative paths in the buildable source include [packed notes](source/game.asm#L1408) from duration through fractional decay and timer lookup, [hold frames](source/game.asm#L10400) from owner and frame number to paired patterns and per-member adjustments, and [text](source/game.asm#L14050) from a destination header through biased tile writes and row advances.

[Verification](verification.json) rebuilt all 40,976 bytes identically. Confirmed the refreshed copy contains all 14,196 source lines in order and checked unit labels against recorded source locations. Final editorial acceptance pending.

## Final editorial acceptance • pass-002

The frozen inputs match the current map, state and pass-002 after redirect. Checked the [palette thresholds](source/game.asm#L2831) and spelled out the five starting rounds. Reviewed the [landing correction](source/game.asm#L6679), [edge walk](source/game.asm#L7740), [return patterns](source/game.asm#L10180), [pad priorities](source/game.asm#L13871) and [interrupt boundary](source/game.asm#L14158). R01-FFF2 remains factually unresolved. No pending editorial work.

The [strict audit](audit.json) passed for all 351 entries and 376 units. [Fresh verification](verification.json) rebuilt all 40,976 bytes identically. Confirmed the source hash and compared the refreshed [reading copy](reading-after.asm) with all 14,196 lines of buildable assembly.
