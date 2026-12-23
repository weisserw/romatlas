# Round 1 redirect handoff

- Input: pass-002. Map, state and commentary unchanged. Accepted 524292/524304; proposed +12, leaving 0 unknown. No rejection review: no unknown byte is left without a proposal.
- Apply `analysis/redirect/r1-a1/proposed-regions.json` (physical offsets, kind Data, Static). Rerun `propose.py` first.
- Ready: L1 (12 bytes), L2 (rooms and scripts), L7 (text, packs, sprites, songs), L8 (4 rooms), L9 (pack split), L10 (4 overrun copies), L11 (song $19). Resolved: L3, L4. L5 improved. L6 deferred: no caller source left to search.
- No accepted code/data classification was contradicted. Several broad labels and ends were wrong; the proposal replaces them.

## Commentary corrections
- 1105 messages with a portrait byte, not 1290.
- 93 rooms, not 89; 30 packs, not 29; PackParameters is part of pack 0.
- Room bytes 5-6: init routine. Byte 7 high nibble: animated patch count. Third cell table: destination rooms, not script offsets.
- 0xFD71-0xFF6B: unplayed tail of the $FB00 sample.
- Trailers are segment headers.
- Bytecode does not use five of the six bytecode-related bug forms; the sixth (SetFlagsAddressShift) has no visible effect.
- Song $19 pattern count is one too high.
- Decoded script opcodes: `scriptwalk.py`, listing with `sdis.py START END`.

## Not decoded
- 1666 RoomTable bytes; 13 bytes at $B098; 64 bytes at $CA1E; 13 stray bytes in the song streams.
- Script command 34 operands 0x6669 and 0x6678 do not start on a message.
- Third trailer address $FF80.
