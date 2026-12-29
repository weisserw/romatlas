# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Prefix before SaveAudioRegisters

Redirect candidate from pass-001 at file [0x1EB29,0x1EB2C), bank 15 at CPU $AB19 in the lower MMC1 pair [14,15]. The bytes could rotate $06DF through carry and fall through into the save helper. See the adjacent RestoreAudioRegisters RTS and both calls directly to SaveAudioRegisters. ClearChannelArea in flight code ($961D) clears **through $06DF inclusive** ($0695 plus 74). By contrast the score loader's indexed clear at $A9B2 reaches $06CF. Check whether carry in or the resulting status has any other supported use with the save convention. The broad clear alone establishes shared workspace bounds only. Consider whether the prefix belongs to another instruction stream or table before accepting any entry.

## Interpretation limits

The canonical BIT at [SlowDuty](source/game.asm#L1194) consumes the alternate LDY immediate. The second callback starts in its operand and joins at AnimateDuty. Both paths are described in the same physical unit. The replicated reset stubs describe high aliases. After the serial reset the remaining fetches can be from the fixed image.

The two recording libraries have bounded data runs, but the precise last audible nibble and DMC tail consumption remain uncertain. Instrument, phrase, envelope and event fields describe observed layouts and static consumers, without a claim to original song or resource boundaries. The field names for orbital pickups, contacts, procedures and late scenes follow the checks and state effects. Exact object identities and original terminology are uncertain. Overlays can assign distinct meanings to an address on different screens. A static handler label does not establish natural access.
