# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001

The listing uses mechanical actor names. Shape, direction, slot lifetime and contact behavior are recoverable even where a character's on-screen identity and the ordinary route to it remain uncertain. In particular, see UpdateSeparatingPair, UpdateMultiPartEmitter and UpdateEmergingActor. A type can share a handler with other types. The active bit is separate from the dispatch index. The split return arrays document all 127 nonzero indices.

A 24 by 24 walk beginning at LabyrinthRecords consumed exactly the bytes up to RoomOverlayMasks. Each step advanced by one plus the low nibble of the header. This proves the boundary used by the row walker. It leaves some optional room payload details open. The room grid occupies the high actor work area during construction. Later handlers repurpose its bytes.

The [redirect walks](../analysis/redirect/r01/results.txt) establish 103 distinct compressed ranges across windows 0–3. Directory IDs in label suffixes are decimal. Source comments give hexadecimal IDs and expanded 16-byte cell counts. Physical order can differ from selector order. Stream boundaries do not identify the artwork or establish that every ID is requested. The byte before TitlePatternStream has no established decoder role.

Window 2 ID zero points at compact glyphs. Treating them as compressed data stopped inside a glyph after an implausible $324A output bytes. IDs $0D and $0E are null. ID $0F points at QueueGlyphStrip. Environment row 2 would request it through group 4, but the established scene, corridor, surface and special room selectors omit row 2. Group word 15 has no validated pattern list contract.

The sprite pointer planes include eight direct coordinate references. Treating those as headers would send coordinate reads into code at $F8D0, $ECE8 or $FCF8. The remaining 132 IDs account for the entire record area. Ordinary use of the exceptions remains open. See [redirect findings](../analysis/redirect/r01/handoff.md) for the exact lists and indices.

Message, scroll and cue labels identify pointer destinations. A destination can be shared or entered from another stream. Review lengths describe physical fragments and do not establish exclusive use.

Flags and temporary storage have aliases. In particular the display queue shares the stack page with scratch buffers. Actor velocity, fractional position and target fields double as tile addresses, message pointers, prices, phase counters and child links in other handlers. The header comments describe those changes. A direct indexed operand with a biased base can lie numerically before the physical table. Only the effective reads identify the consumer's data. Fixed-window call names follow the selected window on the known path. The random mixer deliberately reads whichever window is mapped.

The alternate envelope scale, page fill, direct sprite append, two selector variants and short pose initializer have local static contracts. Ordinary callers are uncertain. The TGL shortcut comparison and the title sound-test chord come from code. Successful natural activation was not established by this review. No conflict with pass-001 classification was found. No structural lead is open.
