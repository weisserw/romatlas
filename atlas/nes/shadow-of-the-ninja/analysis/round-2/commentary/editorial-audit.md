# Pass-002 final editorial review

Reused the [round 2 inventory](review.json) and the [redirect comparisons](../analysis/redirect/r2/review.md). Reviewed all nine unknown notes against their neighbors. The physical byte at $0935F precedes the down-right path in PRG 4. A skipped literal and a spare return remain possible. The other notes agree with their boundaries. Ten bytes remain unknown.

[Shot probes](source/game.asm#L15434) use the velocity signs as bits 1 and 0. Signed X,Y pairs at file $093D1 are (64, −64), (64, 192), (−64, 64), (192, 64). Corrected the reversed vertical names, made horizontal names explicit and restored the probe paths to ReflectDiagonalShot in the inventory. A vertical reversal returns $FF before the horizontal test. [ApproachPlayerHeight](source/game.asm#L15297) uses the unindexed player Y pair at $630 and $640. Replaced actor vector aliases there.

[DispatchByte](source/game.asm#L31762) wraps Y when fetching the second byte at selector $7F, unlike DispatchWide with its high-byte correction. This is an indexing limit, with no claim that a caller selects that value. Checked the [bank stub](source/game.asm#L23850) and [pickup unwind](source/game.asm#L25983) against the prior review. The stub leaves bank restoration to its caller. Pickup removes one return under the documented stack precondition. Retained [semantic limits](uncertainties.md), including patched progression.

[Inventory check](../analysis/commentary-2/check.py) passed physical partition, unit coverage, source locations and symbolic control targets. Reviewed digit-bearing names for address leakage, numeric operands and shared RAM aliases. Counts, masks, comparison values and physical bank numbers retain their meaning. Source line numbers are unchanged. No map or evidence edits.

The initial audit flagged 19 decimal addition labels such as Add96 that also parse as hex. Replaced them with effects such as OffsetActorX and RaiseVolume. [Final audit](audit.json) passed for 1,118 regions and 2,077 units. Its fresh verification reproduced the input byte for byte and refreshed the reading copy.
