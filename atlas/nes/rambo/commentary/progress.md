# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff on pass-002

Preserved [all pass-001 commentary](../analysis/round-1/commentary/progress.md) before preparing the changed baseline. Compared both frozen files with the new map and state. All 522 previous mapped ranges retain their boundaries, bank views and evidence. The generated assembly differs only in comments and spacing. Checked prior source hashes against the accepted review, assets and layout against this baseline, and the full [inventory](review.json) for contiguous physical coverage, unit boundaries and source locations.

All 523 entries and 779 unit fragments reviewed across 26,710 code bytes and 104,378 non-code bytes including the exception. Kept the established names and explanations, including [script dispatch](source/game.asm#L370) and [actor initialization](source/game.asm#L8845). Replaced the prior unknown review with the [unlabeled manual Data note](source/game.asm#L8096) for region 663 between the scene return and transition. Three lines of commentary changed. No source lines shifted. [Uncertainties](uncertainties.md) cover the unresolved byte, actor identities and pool subdivisions. No deferred ranges or new redirect questions.

[Fresh verification](verification.json) matched all 131,088 input bytes. The [refreshed reading copy](reading-after.asm) has SHA256 4f6376a12881d2218925c2d2c2f4be72d2c0ec5f5c5a4fc87ee6887fb83a5f29. Both frozen files match the current map and state. Final editorial acceptance pending.

## Pass-002 final acceptance

The [strict audit](audit.json) passed after redirect and refreshed the reading copy at the same hash. All 523 regions and 779 unit fragments passed with zero pending records. The current source rebuilt byte-identically. The [editorial decision](editorial-audit.md) retains the single exception without assigning meaning.
