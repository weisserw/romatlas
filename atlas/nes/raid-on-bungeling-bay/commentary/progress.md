# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 reviewed

All 92 regions reviewed across physical $0000–$600F inclusive. The [inventory](review.json) has 456 units covering 24,592 bytes without gaps, including 309 code sections and 147 data or field sections. All source locations were checked against their labels. No deferred ranges. Editorial audit remains pending for final acceptance.

[Source](source/game.asm) names all direct transfer targets and memory operands across 5,422 instruction starts. It separates scratch aliases such as DigitSource and DrawOrientation, biased tile indexing, and the two interpretations of the shared view vector. Examples include [factory damage](source/game.asm#L3832), the [visible slot dispatcher](source/game.asm#L5399), the [NMI handshake](source/game.asm#L6299) and [sector lookup](source/game.asm#L7951). Small arithmetic literals and one-off register values remain inline. [Uncertainties](uncertainties.md) cover the independent title entry, auxiliary signal and mobile identities. Prior gameplay observations remain scoped to their recorded routes.

The initial symbolic rewrite and subsequent alias passes verified byte-identical. The final [verification](verification.json) matches input SHA-256 577ceb8c441276aee3aec3f86a0592c84d57e2f97675dd84b07fd06dc4a3b213 with game.asm SHA-256 867bb301a9dea45efe296fe60fce63726648fa2c76853a7ce350ae7e4231c54f. Refreshed [reading copy](reading-after.asm). Frozen artifacts, map and state unchanged. The local drafting material in ../analysis/notes1 is tied to this baseline and would overwrite edits if replayed. Maintain the assembly directly going forward. [Toolkit report](../analysis/toolkit-issues.md) has no findings in this phase.

## Round 1 · final editorial acceptance

After redirect, revised supply, timing, competitive mode, pause and hardware comments plus field aliases. [Editorial review](editorial-audit.md) accepted all 92 regions and 457 units, including a new PauseFlight section. No deferred ranges. [Audit](audit.json) and [verification](verification.json) passed byte-identically, and [reading-after.asm](reading-after.asm) was refreshed. Final game.asm SHA-256 52ce81c29f71578c7d840e98acdbc8ed4b2d7f5d90aca821732bb9a21470a70b supersedes the earlier source hash. [Uncertainties](uncertainties.md) reflect the tested competitive routes.
