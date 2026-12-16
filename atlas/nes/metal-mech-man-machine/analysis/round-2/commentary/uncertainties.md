# Pass 002 uncertainties

All five gaps are single $60 bytes. The [prior comparison](../analysis/redirect/r1-contracts/review.md) and [edge inventory](../analysis/redirect/r1-contracts/audit.txt) apply. A redundant RTS and a data byte still fit each location. A new independently supported exit convention enclosing one of these bytes, an alternate entry or a mapped data use could distinguish them.

* R1-DIR at [file $7C87](source/game.asm#L1452) and [file $1C84E](source/game.asm#L12737). The first directory setter returns via AdvanceTrack. The fixed copy returns inline before the gap. Both repeat handlers start after the gap.
* R1-TICK at [file $7E7C](source/game.asm#L1737) and [file $1CA2E](source/game.asm#L13023). The flush routines return directly to the tick callers. Nonzero duration branches enter the envelope handlers beyond the gaps. Both audio pairs above use [2,3,14,15] for the first site and [null,null,14,15] for the fixed copy.
* R1-IMPACT at [file $19E66](source/game.asm#L8419), [12,13,14,15]. The third landing probe transfers to FindHitActor, which returns to the caller's restore. BeginMechFall begins one byte beyond the gap at $9E57.

R1-STOP is resolved structurally. Known failures skip both setters. Their execution remains unproven. The reset stub overlap still has no established alternate execution view. Some actor identities, animation variants and internal divisions of mixed resources remain uncertain. The [chamber comparison](../analysis/redirect/r1-contracts/review.md#late-progression-follow-through) used edited entry conditions. Both branches retained $FA health, so the observations leave natural defeat and victory timing open.
