# Commentary progress · pass-004

Prepared a fresh baseline after preserving the [accepted pass-003 tree](../analysis/round-3/commentary/). The [full reconciliation](../analysis/c4/reconcile.py) retained all 955 matching regions, including their entry views, names and unit reviews. Corrected 151 region locations that pointed at blank lines. Reviewed the single new Data entry at file $3C140 and updated its [source note](source/game.asm#L7146). The meaning of $60 remains [unresolved](uncertainties.md).

All 956 regions and 898 distinct units reviewed, with no deferred ranges. The [fresh verification](verification.json) rebuilt byte-identically and [reading-after.asm](reading-after.asm) was refreshed. [Final editorial review](editorial-audit.md) and [strict audit](audit.json) passed.
