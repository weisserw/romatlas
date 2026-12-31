# Round 3 · pass-003 commentary

Preserved [round two](../analysis/round-2/commentary/progress.md) before fresh preparation. [Reconciled](../analysis/c3/reconcile.py) all 426 unchanged regions and 1,574 units by physical extent, evidence, views and source dependencies. Added four one-byte [Manual Data exceptions](uncertainties.md) with location labels and unresolved meanings. Reviewed all 430 entries and 1,578 units across 131,088 bytes, including 23,779 instructions in 223 code regions. No deferred ranges.

[Editorial review](editorial-audit.md) covers [pickup pose comparisons](source/game.asm#L22953), [runner intervals](source/game.asm#L28103) and [tile streaming](source/game.asm#L18532). Retained the [contact explanation](source/game.asm#L9952) linking stance, shared band windows and vertical rejection. Full map coverage includes the four exceptions and makes no additional execution claim.

[Strict audit](audit.json) passed, including fresh [byte-identical verification](verification.json) with ROM SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. Confirmed the refreshed [reading copy](reading-after.asm) contains the buildable assembly verbatim.
