# Investigation ledger

Round 1 reviewed every physical range. Addresses below are CPU addresses; banks are 16 KiB (bank n = 8 KiB banks 2n, 2n+1).

## Layout
- Bank 7 ($C000-$FFFF, fixed) holds all game code. Banks 0-6 hold data at $8000-$BFFF plus a reset stub at $BF00-$BF5C.
- Every bank starts with $FF and $30+n. SwitchPrgBank ($D96A) compares $8001 with the wanted number and writes MMC1 until it matches.
- Code runs from RAM in two places: ResetMapperCode copied to $0100, and a VRAM writer generated at $7194 from the $F28C template.

## Formats and the evidence for their bounds
- LZSS ($F01F): flag byte, low bit first; 1 = literal, 0 = 12-bit distance and 4-bit length+3; distance 0 ends the stream.
  Every stream was decompressed to its end marker, and that end is the start of the next object or of zero fill.
- Animation package ($EB72/$ED62): 7-byte records at $8002 (script, tiles, dx, dy, flags). 119 records in banks 0-6 all parse.
  Scripts end with $FF, again exactly at the next object. Flag $20 chains to the next record.
- Sound (bank 1, engine $DA84/$DAFA/$DCF3): 34 headers at $A630, 5-byte channel entries, streams with commands $8x-$Fx,
  period table $BE61 (72 words, 12 notes for each of 6 octaves; corrected in round 2 from 80 words).
- VRAM list ($D74B): address, length, data records until $FFFF. Single block ($F296): the same with one record.
- Board: $0380, 49 cells; bits 0-2 owner, bit 6 reserved for the editor, bit 7 hole.
- Cursor nodes: 12 bytes (X, Y, nine links, mode) at $A901, $A931 and $A9C1.

## Bounds settled by consumers
- $D1AF nine jobs, $DB44 nine handlers and $DD52 four handlers: each table ends at its own first target.
- $A630: 34 words. The word after them ($A674) is the silent stream A0 FF.
- $BE61: 72 words, then $FF fill from $BEF1 to $BF2F. PlayNote ($DB7E) does no range check. The words fit the pitch formula from
  C2 within 4.4 units, and the highest pulse entry in any stream is 71. Entries 72-74 and 76-79 are never read. Sound $14 reads
  entry 75 (triangle note $3F at $BBAA, plus 12), which is fill, so it plays period $FFFF. Noise notes do not use the table.
- Bank 1 has $FF over the first 48 bytes of its reset stub; the bytes from $BF30 match the other banks and are mapped as code.

## Static-only claims (structure supported, use not shown)
- Routines and jumps with no caller found: $CC1A, $E07D, $E1DA, $E8D2, $F0BF, $F69D, $F6A7, $FC45.
- $B10A in bank 1: a complete channel stream that no header names.
- $C8E5 (01 02 03 04) and $AE59 (four attribute addresses): no reader found.
- $BBB3 in bank 2: ASCII message, no reader found.
- Reset stubs in banks 0-6: identical to the fixed-bank stub; they matter only if such a bank is mapped high at power-on. Not executed.
  (Later: run in the emulator with the mapper set by hand, rounds 1 and 2. Bank 1 has only the end of the stub; see ResetStub0.)

## Open questions for later phases (none affects classification)
- Exact meaning of record flag $10 and of sound command $9x, which stores one byte in $035A and $5F.
- Clip labels follow the move-vector tables and literal calls. CaptureClipA/B are named from their call sites, not from their pictures.
- Several labels cover routines with more than one job (TitleMenu includes the options loop); commentary may split them.
