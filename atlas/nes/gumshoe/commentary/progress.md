# Commentary progress — pass-002

Preserved the entire [pass-001 tree](../analysis/round-1/commentary/progress.md) before preparing the new verified baseline. The [inventory](review.json) covers 609 regions and 1,930 units across the header, all four PRG windows and CHR. It accounts for 52,446 code, 56,475 Data, 475 text, 21,692 padding and 32,768 image bytes. No classified range is deferred.

The revised [demo boundary](source/game.asm#L32067) separates the four requests from the initializer. The one new Manual Data designation records a user choice. Its meaning remains unknown. All other reviews carry forward, including [strip assembly](source/game.asm#L1074), [shot timing](source/game.asm#L5972), [audio priority](source/game.asm#L8930) and [encounter contact](source/game.asm#L25806). See [editorial findings](editorial-audit.md) and [limitations](uncertainties.md).

The [source](source/game.asm) passed [fresh verification](verification.json) against all 163,856 input bytes. The [reading copy](reading-after.asm) was refreshed and checked against the listing. No ready leads consumed or produced and no new toolkit issues.

The final [toolkit audit](audit.json) passed all 609 regions and 1,930 units, repeated the byte-identical rebuild and refreshed the reading copy.
