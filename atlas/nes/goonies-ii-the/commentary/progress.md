# Round 4 · commentary and final editorial acceptance · pass-004

Preserved the [pass-003 commentary](../analysis/round-3/commentary/) before preparation. Input and output remain [pass-004](../maps/pass-004.json). State, current export and frozen copies match SHA-256 43ccaed336667cff04419a0aef683ead1c55044df0edc47c5ab13034fd0169d4.

[Reconciliation](../analysis/pass4/commentary.py) preserved 699 reviewed regions and all unit records. The three revised boundary notes at [1870](source/game.asm#L1870), [9115](source/game.asm#L9115) and [17110](source/game.asm#L17110) explain the possible branch and returns. No new labels, executable views or inferred meanings. [Manual exception](../analysis/fallback.md) covers four bytes. [Uncertainties](uncertainties.md) retain the evidence limits. No deferred source or editorial work, no leads consumed or produced.

[Editorial review](editorial-audit.md) and [strict audit](audit.json) passed on 702 regions and 1,273 units. [Fresh rebuild](verification.json) matched ROM SHA-256 b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. [Reading copy](reading-after.asm) refreshed.
