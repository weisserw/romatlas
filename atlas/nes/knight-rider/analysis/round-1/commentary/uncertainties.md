# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect checks, file offsets include header

* Menu view [2,3,6,7]. LicenseScreen loads $A85B (file $686B). The 21 bytes through file $687F are spaces, apparently a skipped script prefix before LicenseAndEndingText at $6880. Inspect TypeLicense's initial Y and first nonspace, and the palette source extent before deciding if the Data/Text split should move. No code conflict.
* Road view [4,5,6,7]. DisableClock, DrawTurnSprite and DebitWeapon occupy file [$9D36,$9D3F), [$9D3F,$9DA1), [$9EA4,$9EC5). Compare their return paths, clock bit, turn sign and ammunition invalidation to ArmClock, ChooseTurnIndicator and the actual fire handlers. Check direct and indirect roots independently. Their observed mechanical roles don't establish natural entry.

IRQ word at file $1000E points to CPU $FEFE, at the JSR StoppedFailure opcode in CheckFinalOutcome, fixed physical bank 7. Reset sets I and the listing contains no CLI. Check the vector bytes and surrounding call before treating the IRQ word as an executable entry. No alternate instruction boundaries proposed.

The wave/modulation writes in LoadWave and related routines target FDS addresses. The cartridge header indicates MMC1, so their presence alone gives no evidence for an audible expansion channel. CHR page 27 has no firm scene association. For the larger mixed blocks the notes describe confirmed indexing, strides and recognizable events from pass1/meta.py and the corresponding consumers. The full set of nested stream boundaries, which animation frames can be selected, and unused tails within these blocks remain uncertain.

[LicenseScreen](source/game.asm#L2692) and [LicenseSpaces](source/game.asm#L2992) · [DisableClock](source/game.asm#L5106) · [DrawTurnSprite](source/game.asm#L5118) · [DebitWeapon](source/game.asm#L5308) · [CheckFinalOutcome](source/game.asm#L11990)
