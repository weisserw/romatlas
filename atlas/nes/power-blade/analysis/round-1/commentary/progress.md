# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary handoff

Reviewed the entire pass-001 listing, all 803 physical regions, including notes on the four unresolved bytes. The 1,431 inventory units include routine fragments where evidence or CPU views split a routine. Code coverage is 33,641 bytes across 15,175 instructions. No classified ranges deferred. The verified source in source/ and review.json are authoritative. The local initial editing scripts in ../analysis are historical working material.

[ChooseSector](source/game.asm#L2282) ties Start to the sector lookup. [ComposeSprites](source/game.asm#L4554) covers piece lists, mirroring and OAM order. [AddOrbitRadius](source/game.asm#L10088) explains the repeated vector addition. [MixAudio](source/game.asm#L15155) covers channel priority. [Symbols](source/symbols.inc) includes zero-page aliases, object arrays, bank arguments, hardware and input masks. Dispatch tables now name their destinations directly.

[Fresh verification](verification.json) matched the complete input SHA-256 d6b342017bf154db5f1fce8c0ebe454cbc195fee4483a3094cc4edfffe08ba90. [Reading copy](reading-after.asm) refreshed after verification. The frozen map and state match their workspace counterparts. Editorial audit remains pending for final acceptance.

Redirect should review [limitations](uncertainties.md), including the four $60 gaps, [possible table execution](source/game.asm#L18370) and the [sector closing path](source/game.asm#L3769). No assigned lead IDs consumed or created. Whole-ROM classification remains incomplete.
