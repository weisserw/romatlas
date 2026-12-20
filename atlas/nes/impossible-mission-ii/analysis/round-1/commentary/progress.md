# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001a handoff

Readability review now covers all 143 regions and 805 units in [game.asm](source/game.asm). The unchanged inventory includes 28,506 code bytes, 36,774 data bytes including the header, 65,536 CHR bytes and 272 explained unknown bytes. No classified ranges deferred. Checked every source location and retained the five alternate operand entries as aliases. The local [reading copy](reading-after.asm) was refreshed after [byte-identical verification](../analysis/commentary1-verification.json). Final editorial audit remains pending.

The PRG views have distinct gates and RAM aliases. Follow DrainVideoQueue for the two packet formats, FetchActorCommand for relative script flow, DecodeRoom for six-bit packing and BuildSprites for OAM and pixel-mask contact. The first link attempt exposed relocatable data targets. Each PRG span now has its CPU origin while retaining physical output order. The initial comparison labels conflated several branch conditions. Explicit register comparisons and common destinations now separate them. [Uncertainties and redirect questions](uncertainties.md) remain independent of this review. The one-pass local editing script was specific to the frozen input and should not be applied over later edits.
