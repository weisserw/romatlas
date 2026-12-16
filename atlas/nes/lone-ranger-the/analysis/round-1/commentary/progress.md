# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current-source review complete

Reviewed all 1,280 inventory entries. The 1,699 physical review segments cover exactly 306,179 classified bytes across 1,212 distinct named units. This includes 39,624 bytes of code (18,192 instructions), 266,555 bytes of non-code and all 59 inline vector lists. The other 210 entries contain 87,053 unknown bytes with boundary notes. There are no deferred classified ranges. Classification remains 77.86%. The editorial audit stays pending.

[Source](source/game.asm) and [shared symbols](source/symbols.inc) cover the scene, actor, display, audio, text, controller and mapper paths. Examples include [hand scoring](source/game.asm#L2797), [interlude graphics selection](source/game.asm#L12929), [moving supports](source/game.asm#L14421), [six-byte map entries](source/game.asm#L20839) and [inline dispatch](source/game.asm#L25242). The camera compensation routine uses Y then X, each with a signed high byte. Later player routines reuse the scratch bytes for tentative positions. Uncertain field identities and window references retain local mechanical names. See [remaining questions](uncertainties.md).

The [fresh verification](round1-verification.json) rebuilt the original SHA-256 ea2e095bf09f5cdbc54559c2dd524da4f0470937e45537fb82716324e6c832ca. Refreshed [reading copy](reading-after.asm). Checked every source location, contiguous unit coverage of each classified region, and the full scaffold partition. The baseline and phase-1 state still match current.json and analysis/state.json. No lead IDs were supplied. Round-one rendering scripts under analysis are historical and tied to this baseline. Do not run them against later or manually revised source.
