# Commentary progress · round 2 · pass-002

[Round 1](../analysis/round-1/commentary/progress.md) preserved in full before preparing the changed baseline. Frozen assembly differs in five gaps covering 31 bytes. Checked ROM and layout equality, matched all 328 carried regions on identity, physical range, type, evidence and views, then relocated source links by label. Replaced five prior unknown records with eight reviewed regions and units. The [review](review.json) covers 163,856 bytes in 336 entries with 615 units. Checked source links, contexts and opening comments throughout. No deferred ranges.

The [source](source/game.asm) now explains the mirrored reset, displaced preset loop, PPU suffix and pre-vector trailer. The branch into a JSR operand retains its literal target. Controller notes follow the recorded A, B and Start samples. See [limitations](uncertainties.md). The one-pass carry script in ../analysis/c2 assumes the original round 1 source and must not be rerun on subsequent edits.

Configured verify passed twice for 5fc0d3f2…a510a, [byte-identical](verification.json). Read refreshed the [reading copy](reading-after.asm). No new structural questions or toolkit issues. Current-source review complete, final editorial audit pending.

## Final editorial acceptance · pass-002

[Editorial review](editorial-audit.md) complete across 336 regions and 615 units. Clarified shot scratch reuse, projectile page, plane freeze, maneuver format, payout and hover mechanics. Updated source links. No pending ranges or structural leads. [Audit](audit.json) passed for game.asm faba617d…a6214 with a fresh [byte-identical rebuild](verification.json) and refreshed [reading copy](reading-after.asm). The structural result remains 163,856 classified bytes and zero unknown. [Gameplay and historical uncertainties](uncertainties.md) remain separate.
