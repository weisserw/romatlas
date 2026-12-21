# Pass-003 commentary

Preserved [round 2](../analysis/round-2/commentary/) before preparation. [Reconciliation](../analysis/reconcile3.py) checked all physical ranges, unchanged execution views and evidence, generated assembly changes, assets, reviewed units and source locations. Retained all names including BounceVertical and StationPattern. Updated the two [generic data notes](uncertainties.md) after checking callers and the selector bounds. The exception supplies no new evidence of use.

All 1,172 code, 260 data and 14 image regions and 1,872 unit records reviewed. No deferred source. [Verification](verification.json) reproduced all 262,160 bytes identically with SHA-256 b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699. [Reading copy](reading-after.asm) refreshed.

## Final editorial acceptance

Checked [BounceVertical callers and jump](source/game.asm#L4977), [station selection and wrap](source/game.asm#L9312), and [ClearFinalState](source/game.asm#L31844). Retained the prior editorial corrections and explicitly identified both manual assignments in place. No source links moved. No outstanding editorial issues.

The [strict audit](audit.json) passed for 1,446 regions and 1,872 unit records including the symbol check. [Fresh verification](verification.json) reproduced the full ROM identically with the digest above and refreshed the [reading copy](reading-after.asm). The [two bytes](uncertainties.md) remain semantically unresolved.
