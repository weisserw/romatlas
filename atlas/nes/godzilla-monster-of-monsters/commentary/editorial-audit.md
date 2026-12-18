# Final editorial audit

## Scope
Map pass-003: 262160 of 262160 bytes classified, 1693 regions. Review records: 1693 regions and 2465 units, all reviewed.
- Banks 0-4, 6 and 7, live code: read in full against the comments in round 2. Round 3 read bank 0 again, the places named in the corrections, and the routines behind each constant or RAM name that was in doubt.
- Bank 5, chr, const, ram and hardware notes: only briefly checked in round 2, checked against the source in round 3.
- Stale tails: a script compared every instruction with its live original; the prose was not read again line by line.

## What round 3 corrected
- The six corrections of analysis/round-2/redirect-handoff.md.
- Wrong names for shared RAM: the board code used hexRow/hexColumn for a picture pointer and for edge tiles, "bitsWritten" for a scratch byte, msgVram for the board map, cutscenePage for the epilogue text pointer. In the title palette the names of countdown and reload value were swapped.
- Wrong or incomplete statements: skips inside a tile macro write blank tiles; the arena macros are not simply the first ones; the third story picture has 16 rows, not 18; TickAiButtons holds back only B; soundFlags bit 0 is not a resume flag; "fade target reached" was missing from chanFlags.
- Numbers: 70 new constants (CHR pages, sound channel, limb, frame and button bits, board values). An unused RAM name was removed.
- The evidence header of source/game.asm now separates pad-only, patched and code-only facts.

## Checks run on the final source
| Check | Result |
|---|---|
| tools/check.sh and commentary.py verify | byte identical |
| commentary.py audit | passed, 1693 regions, 2465 units |
| tools/gates.py (archive recipe, in memory) | accepted, 17 files; no address-like names |
| tools/crossref.py | no comment names a missing symbol |
| tools/build.py gaps, raw | no unnamed target or uncommented routine; 33 numeric operands, all in stale code and each with a note |
| Bank 5 decoded with the consumer's rules | every macro set, sky and picture ends where the next block begins |
| Stale tails against live code | same opcodes and lengths; all tails end alike |

## Limits
- One reader compared text with code. Byte identity and the audit do not test comments, so single errors may remain.
- Many small numbers stay numeric: coordinates, timers, sprite numbers, state numbers and bank numbers.
- Music streams, sprite records, tile patches, tile macros and level columns are described by format, not item by item.
- No emulator run in this round. Open meanings: uncertainties.md.
