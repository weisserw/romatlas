# Editorial acceptance · pass-003

The current [reading copy](reading-after.asm) and [inventory](review.json) retain the full review of 13,996 decoded instructions and the classified resources. Both unknown bytes have explicit notes. The [phase record](progress.md) identifies the carried checks and the [uncertainties](uncertainties.md) distinguish possible entries and unconfirmed meanings.

I traced how EncodeResumeState turns descriptor fields into bit positions, how ResolveMapTile combines directory pages and columns before the two finer indices and quadrant, and how DecodePatternPiece distinguishes raw groups from omitted bytes. The first review exposed displaced comments and shared RAM name errors. The corrected stages survived the subsequent source comparisons. The pair test now distinguishes restoring the left status from forcing either carry result. The extra sound skip states its cursor precondition.

For the final changes I compared the actor tables and replay pushes against the decoded targets. Both tables use IgnoreActorCommand for slots 0, 2 and 5. Replay bypasses slot 6 and stacks the continuation below the handler. AlternateReplayReturn has no demonstrated caller. Gauge comments now distinguish clamped and hidden pairs. The inventory links each named unit to the explanatory lines immediately before its label. The symbol scan found no address tags or suffixes, and direct memory operands use named symbols.

Editorial acceptance covers the current listing. It leaves the two [structural questions](../analysis/redirect/r03-review/review.md) open. See [audit](audit.json) and [verification](verification.json).
