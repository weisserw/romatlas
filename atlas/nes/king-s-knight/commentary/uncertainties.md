# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* [EndingPrefix](source/game.asm#L2065) has no established consumer. The three descending values follow an unconditional jump. The alternative branch would enter the ending after setup with a BRK fallthrough.
* [StoreObjectPosition](source/game.asm#L6396) shares the coordinate-store sequence and slot contract with CommitActor. Its caller is unknown. [DisableDisplay](source/game.asm#L8444) instead has a direct caller and overlaps the BIT operand.
* [SecondShotHit](source/game.asm#L6470) passes offset two to [HideShot](source/game.asm#L2685). The writes set scratch Y, the first hit budget and second sprite Y to $FF, preserving the second record’s Y. The [redirect check](../analysis/redirect/r1-review/review.md) settles the RAM alias. Gameplay consequences remain untested.
* The spell, formation and enemy names reflect table consumers and arithmetic. Specific character associations, effect names and natural reachability of late scenes remain uncertain. Stage pointers and repeated deltas support the row interpretation independently of play coverage.
