# Final editorial review · pass-002

Accepted the current [assembly](source/game.asm) and [review inventory](review.json) across the header, 16 PRG banks and 16 CHR banks. The [round 2 comparison](../analysis/r2/carry.py) preserves earlier review credit where physical ranges, evidence and CPU views match. The [redirect check](../analysis/redirect/r2-closure/handoff.md) reconciled six newly classified bytes and all transfer destinations. No classified ranges remain pending.

## Corrections

- [Mode table](source/game.asm#L9302) supplies hit kinds 8, 0, 6 and 0. Object contact instead takes the object type. The [bank 10 routine](source/game.asm#L15230) and [bank 11 routine](source/game.asm#L19701) use the actor type to select a row, then read the hit column with no bounds check. Kind zero drains reserve. Other kinds drain health and skip the warmup reset if the amount is zero. Both subtractions clamp at zero.
- The [first table](source/game.asm#L15282) at file $150C0 and [second table](source/game.asm#L19753) at $172D3 each have 85 selectors, six little-endian local addresses and six nine-byte rows. The effective PRG slots are [10, 11, 14, 15]. The rows match and end exactly at CPU $9147 and $B35A respectively. All 151 bytes per copy now assemble from labeled fields. The full set of reachable hit kinds and the reserve's in-game terminology remain unsettled.
- [Title transfers](source/game.asm#L7122) follow a 16-byte sprite palette. Six PPU writes account for the other 94 bytes. Named sources now connect the HUD, title, panel and fixed-screen transfers to their data. [Frame resolution](source/game.asm#L26935) distinguishes pointer pairs from collision bounds at the same addresses.
- Corrected stale branch names in the scrolling thresholds, contact loops, attribute packing, actor movement, sprite clipping and menu paths. Named shared scratch slots for their local uses, including title selection, password index and decimal output.

## Checks and limits

The [inventory check](../analysis/r2/editorial/check.py) found 1,349 reviewed regions, 1,552 named units and 2,103 fragments covering each of 262,160 bytes once. It checks unit labels, source locations and obvious branch alias conflicts. The remaining eight literal memory operands are seven unexplained reset stores and the copy of the final password palette byte to $0773. [Repeated pairs](source/game.asm#L12356) and [reflection flags](source/game.asm#L27125) retain boundary notes because their readers are unclear.

[Static returns and empty titles](uncertainties.md) retain their reviewed limits. Reachability, a complete art index and exact character identities remain outside these findings. The editorial changes leave the structural map and evidence untouched.

The [full audit](audit.json) passed and [fresh verification](verification.json) reproduced the original SHA-256 `e22f7a2adda4e63ebb9f9d7f2f66c40322c1ded0c3246dd5a2eeefd2dfeb9ac1`. Confirmed the refreshed [reading copy](reading-after.asm) contains the audited source line for line.
