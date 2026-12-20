# Round 2 commentary handoff

Both map and state changed. Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparing pass-002. Compared generated source, physical intervals, evidence and views. [Carry and checks](../analysis/comment2.py) matched unchanged reviews, rebuilt 14 affected entries, updated dependent units and checked source labels and coverage. [Inventory](review.json) covers 1,182 code, 243 data, 32 image, nine padding and four unknown entries with 894 named units. All 393,227 classified bytes reviewed, no readability ranges deferred. Five bytes still unknown. Editorial acceptance pending.

[Rhythm](source/game.asm#L2691) and [effect](source/game.asm#L2938) keep the ordinary path in mnemonics and explain artificial override fetches. [Mode commands](source/game.asm#L3700) distinguish shared BIT and LDA bytes. [StageLoaderArgument](source/game.asm#L12025) now names its target with a word directive. [Open questions](uncertainties.md) cover the turn switch calls and residual bytes.

[Fresh verification](round2-verify.json) returned byte_identical true. Refreshed [reading copy](reading-after.asm).
