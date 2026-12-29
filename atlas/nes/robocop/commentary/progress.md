# Commentary progress · pass-003

Both map and state changed. Preserved the [complete prior commentary](../analysis/round-2/commentary), including [final review](../analysis/round-2/commentary/audit.json), before preparing the new baseline. [Reconciliation](../analysis/c3/reconcile.py) checked every range and source location, the prior accepted assembly hash, image and layout, and unchanged labels, views and evidence for 1,039 carried entries. The generated assembly differs only by four Manual Data headers. All 1,043 entries and 977 distinct units across 43,027 code and 219,133 other bytes have reviewed text. No pending readability ranges.

Retained the reviewed names and mechanics, including the shared HUD row pointer and reverse ammo read. Revised four inventory descriptions and [source notes](uncertainties.md) to distinguish the sprite, picture, HUD and cell boundaries. Each stays a literal byte of unknown purpose. No new execution evidence or redirect leads.

[Fresh verification](verification.json) passed byte-identically and the [reading copy](reading-after.asm) is current. Final editorial acceptance remains pending.

## Final editorial acceptance · pass-003

[Strict audit](audit.json) passed for 1,043 entries and 1,422 unit records. Spanning records agree, and the 977 distinct units cover the image exactly. The prior review still applies to all unchanged entries. Spawn descriptors share the [Type0Setup format](source/game.asm#L24386). Six generic bytes have local explanations, including the four [Manual Data boundaries](uncertainties.md). No pending names, explanations or ranges. The audit [rebuilt byte-identically](verification.json) and refreshed the [reading copy](reading-after.asm).
