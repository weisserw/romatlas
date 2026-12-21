# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 complete on pass-002

Both frozen inputs changed. Preserved the entire [pass-001 commentary](../analysis/round-1/commentary/) and reattached reviewed names and prose using the prior physical bank, origin and instruction boundaries. Rechecked the affected continuations and replaced the erroneous station instruction view with [three bounds pairs](source/game.asm#L8704). See [source](source/game.asm), [contextual operands](source/roles.inc), and [inventory](review.json). Reviewed 1,172 code, 258 data and 14 image ranges. The 1,872 unit records cover 1,188 named routines and structures, split at physical region boundaries. No current-source ranges deferred.

Examples include [inline dispatch](source/game.asm#L3998), [staged exit](source/game.asm#L15116), [terrain probes](source/game.asm#L20822) and [biased encounter dispatch](source/game.asm#L31666). [Remaining uncertainties](uncertainties.md) include two isolated bytes. Structural classification remains incomplete.

[Verification](verification.json) rebuilt all 262160 bytes identically to b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699. [Reading copy](reading-after.asm) refreshed. Editorial audit remains pending.

## Final editorial acceptance on pass-002

[ClearFinalState](source/game.asm#L31844) clears 48 scratch bytes and writes once to $06FF. DEX leaves FE negative, ending that loop. Checked the other negative-count and wrapping clears, including the ten-byte shot fill that reaches ChargeTicks. Clarified the three RAM fill entry lengths, five-band intro records, station bounds adjustment, pose-zero fallthrough, dispatch timing and sprite formats. Added contextual aliases for stack, slot, burst and temporary fields. Updated source locations and reviewed summaries.

[Audit](audit.json) passed across all 1,446 scaffold regions and 1,872 unit records. [Fresh verification](verification.json) reproduced all 262,160 bytes with SHA-256 b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699 and refreshed the [reading copy](reading-after.asm). The [terminal structural review](../analysis/redirect/r2-tails/review.md) leaves two explained unknown bytes. No classification or archive action in this check.
