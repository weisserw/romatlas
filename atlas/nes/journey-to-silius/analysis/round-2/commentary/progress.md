# Round 2 commentary

Pass 002 covers 32,558 code bytes and 229,600 classified non-code bytes. The [source](source/game.asm) covers all 796 regions including the two explained unknown bytes. All 1,369 fragments across 1,068 named units are reviewed. No classified range is deferred.

Both frozen inputs changed. The [previous tree](../analysis/round-1/commentary/progress.md) preserves the full round 1 commentary. The generated assembly diff contained only three replacements. The [transfer script](../analysis/commentary2.py) checked unchanged ranges, evidence, views, image and layout and carried forward their names and notes. All region and unit source locations were checked against the physical boundaries after editing.

[BossInitReturn](source/game.asm#L13930) and [RollingPhaseReturn](source/game.asm#L15275) document the return left by inline dispatch. [DoubleAdvanceUnitState](source/game.asm#L14464) explains the saved pose and step skipped. This review also clarified the palette backdrop loops, signed steering and jump branches, unit flags and frame masks. The oscillating seeker accelerates every tick and updates vertical oscillation every fourth tick. The segmented boss still projects and scrolls between movement updates.

[Verification](verification.json) passed byte for byte and the [reading copy](reading-after.asm) was refreshed. [Open questions](uncertainties.md) remain separate from readability. Editorial acceptance is pending.

Final acceptance supersedes the pending status above. [Editorial review](editorial-audit.md) and [audit](audit.json) passed on pass 002 with all 796 regions and 1,369 unit fragments reviewed. Verification and the reading copy were refreshed.
