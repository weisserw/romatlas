# Round 3 commentary handoff

Preserved [round 2](../analysis/round-2/commentary/) intact before preparing pass-003. Both live files match the frozen map and state at SHA-256 90c4d16766de2db5c3699d5308f3a0bb6a8d4f94300456602b0352266a5b39857f. The generated assembly differs only by five Manual Data headers. All 143 earlier map records retain their physical ranges, evidence, labels and views.

Reviewed the [five boundaries](uncertainties.md) and adjacent transfers, callbacks and stack behavior against the [prior comparisons](../analysis/redirect/r02-boundaries/result.md). Retained names such as [AfterResultsTransfer](source/game.asm#L7798) and [AfterLayerTransfer](source/game.asm#L13590) as location descriptions. Updated the source and inventory to distinguish the [batch exception](../analysis/manual-fallback.md) from evidence. All 262,160 bytes are classified, including five whose original roles remain unresolved. No new execution claims.

Checked all 148 [regions and 585 units](review.json) for complete physical coverage, descriptions and source labels. Verified the effective PRG slots for 499 code units and the offsets and lengths of all 86 binary directives. No raw numeric memory operands or deferred readability ranges remain. Preserved the prior editorial corrections. Final editorial review and audit are pending.

[Verification](verification.json) rebuilt byte-identically against ROM SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f. Source SHA-256 701bc0240431ef26db45c1b68f44443bf563e5e54ec01c672cce5520148d6db6. Refreshed the [reading copy](reading-after.asm) and checked its body against the source. No new [toolkit issues](../analysis/toolkit-issues.md).

## Final acceptance

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed for the source hash above. The fresh rebuild was byte-identical and the refreshed reading copy matches the source. All 148 regions and 585 units are reviewed. The [manual assignments](../analysis/manual-fallback.md) retain their original uncertainty.
