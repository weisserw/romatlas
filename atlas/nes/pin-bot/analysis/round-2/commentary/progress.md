# Pass-003 commentary

[Previous commentary](../analysis/round-1/commentary/progress.md) preserved in full before preparing a changed baseline. Carried names by checked physical instruction boundaries, retained prior data summaries and reviewed all changed dependencies against [pass-003](../analysis/d2/review.md). Local drafting scripts are pass-specific. Do not replay over later edits.

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover 33,750 code and 162,866 data bytes, adding 7,272 and 21,555 respectively. [Inventory](review.json) has 1,016 reviewed regions and 1,513 units including continuations. Seven annotated gaps account for eight unclassified bytes. No current-source review deferred.

Examples include [screen setup](source/game.asm#L1724), [channel test](source/game.asm#L1778), [rank glyph](source/game.asm#L2290), [signed waypoint steps](source/game.asm#L10322), [26 sound vectors](source/game.asm#L12431) and [contact angles](source/game.asm#L21720). Checked indirect targets and restored aliases for switched transfers, bank-specific lookups and shared RAM. [Residual questions](uncertainties.md) cover ambiguous returns, split instructions, copied tails and uncertain semantics.

[Verification](verification.json) passed after migration, lookup revision and final edits. ROM SHA-256 549575dae837426ba964c74f09fd11ee49fdaf82ae2669c157de5612bf76ff70. Source SHA-256 934a4a9ca9457eac934cbb1da06d4ad7e2c293d5e58abd1ea1db6a09c9ffa56a. Reading copy refreshed. No structural edits or new toolkit issues. Editorial audit pending final acceptance.

## Final editorial acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed across the full pass-003 inventory. Contact grid and mask lookups, credits before initials, ball guidance, shared exits and sprite fields now reflect the checked mechanics. No source review deferred. Eight bytes remain structurally unknown under the [accepted rejection review](../analysis/redirect/r2/review.md).

Fresh [verification](verification.json) rebuilt a byte-identical ROM and [reading copy](reading-after.asm) was refreshed. Final game.asm SHA-256 601b313d1dedb1746dd05b44f713c0a7c4de0f294f21fc819b2cf3af968d795c. No map or toolkit changes.
