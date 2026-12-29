# Commentary uncertainties

## Audio carry input

[Pass-002 review](../analysis/d2/review.md) accepts file [0x1EB29,0x1EB2C) as a Static entry at $AB19 in [14,15,30,31]. [RotateCarryAndSaveAudio](source/game.asm#L1787) uses the final byte of the [indexed sound clear](source/game.asm#L11949). The shared save preserves the rotation flags. The two mute calls skip the rotation. Neither the caller nor the meaning of the shifted bits is established. The [round 1 question](../analysis/round-1/commentary/uncertainties.md) is resolved for structural purposes.

## Playback and storage

[R2 static checks](../analysis/redirect/r2/check.txt) model uninterrupted decoding, including lookahead. [Selection 8](source/game.asm#L2034) uses banks [16,17,30,31]. Its first two reads cross record starts by 58 and 41 bytes. Its third stops 91 bytes before fill. [Selection 12](source/game.asm#L2354) uses [24,25,30,31]. The decoder reads [0x31B56,0x31B91) in the FF run and interprets 29 delay commands there. The playback budget does not delimit storage.

[Countdown](source/game.asm#L11051) selects five [DMC pairs](source/game.asm#L19493) in physical bank 31. Each programmed span crosses one byte into the next object, ending with the first headline space at file 0x3FA50. These results establish neither the last audible symbol nor actual completion. [Boundary analysis](../analysis/redirect/r2/review.md) preserves the physical classifications.

## Interpretation limits

The canonical BIT at [SlowDuty](source/game.asm#L1195) consumes the alternate LDY immediate. The second callback starts in its operand and joins at AnimateDuty. Both paths are described in the same physical unit. The replicated reset stubs describe high aliases. After the serial reset the remaining fetches can be from the fixed image.

Instrument, phrase, envelope and event fields describe observed layouts and static consumers, without a claim to original song or resource boundaries. The field names for orbital pickups, contacts, procedures and late scenes follow the checks and state effects. Exact object identities and original terminology are uncertain. Overlays can assign distinct meanings to an address on different screens. A static handler label does not establish natural access.
