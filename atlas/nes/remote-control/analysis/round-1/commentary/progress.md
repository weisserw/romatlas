# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff · pass-001

Reviewed all 547 [inventory entries](review.json), including 432 code fragments and the one-byte unknown. The 378 named units have 655 inventory slices. No classified range deferred. The [assembly](source/game.asm) explains [voice arbitration](source/game.asm#L1333), [seat selection](source/game.asm#L3167), [bit decoding](source/game.asm#L10115), [escape dispatch](source/game.asm#L10537) and [VRAM transfer](source/game.asm#L12037), among other paths. CHR usage, opaque options and the hook boundary are covered in [uncertainties](uncertainties.md).

Replaced generated code names and direct numeric operands. Checked RAM reuse, bank views, status masks, controller bits, absolute message pointers and register aliases. The naming scanner returned no address-like definitions. Verified coverage against the frozen scaffold and split inventory credit around embedded palette and text data. Current map and internal state match the frozen hashes. The [fresh rebuild](verification.json) was byte-identical to the input. Refreshed [reading copy](reading-after.asm). Final editorial acceptance remains pending by workflow. The source tree is authoritative. Local round-one helper scripts contain baseline-specific working notes and must not be run against later baselines.

## Round 1 final editorial acceptance · pass-001

[Redirect results](../analysis/redirect/r01-text/results.txt) exposed the escape label mismatch. Rechecked all twelve little-endian predecessor words against the [handlers](source/game.asm#L10701) and inventory. Lowercase e and q share setup calls, f and p are the intervening empty handlers. The stacked continuation now uses ResetEscape minus one. Verified the order of all three split NMI dispatches against the physical tables. The [redirect review](../analysis/redirect/r01-text/review.md) leaves physical $1F6C0 unresolved.

[Audit](audit.json) passed for 547 entries and 655 unit slices. The rebuild was byte-identical and the [reading copy](reading-after.asm) refreshed. No pending editorial work. Maps and ROM unchanged.
