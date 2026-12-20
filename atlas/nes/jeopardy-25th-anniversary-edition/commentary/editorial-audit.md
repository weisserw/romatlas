# Editorial audit

Scope: all 774 regions of `source/game.asm`, 131,088 bytes. Every byte is classified in the map.

- All 306 code regions (8,073 instructions) were read before they were named, and every bank was reread in the second pass. The third pass reviewed the changed regions and everything that refers to them.
- No raw ROM, RAM or register operand is left. ROM pointers split into immediate bytes are symbolic, including the far-call numbers passed in X.
- A main address has one name. Thirty-two shared scratch bytes deliberately have several role names, listed apart from the main memory map.
- Screen addresses are written as base + row + column, and CHR addresses as table + tile number.
- Pointer tables and tile scripts use labels. Other data stays as references to the local ROM image.
- The decoders in banks 2 and 3 repeat bank 1's code. The full explanation is with the bank 1 version.
- Related topics, portraits and songs share one format comment at the start of their group. 202 parts have a descriptive label but no comment of their own: 87 topic streams, 64 portrait layouts, 30 portrait tile blocks or counts, and 21 song parts. Parts whose label was not enough have a short note.

## Numbers left as numbers
791 of the immediate operands:

| Kind | Count |
|---|---:|
| Zero: clearing, indexes and carries | 263 |
| Explained by a comment on the line | 146 |
| Bit masks and bit tests | 131 |
| Loop ends, frame numbers and other comparisons | 78 |
| Small additions and subtractions | 68 |
| Loaded values: tile numbers, flags, counts and register settings | 65 |
| Loop counts, starting offsets and delays | 40 |

They are plain arithmetic, or their meaning is given by the routine's comment. Names used only once would not make them clearer. The purpose of five waits is unknown.

These checks were mechanical or made by reading the code. They cannot prove that every interpretation is right; see [uncertainties.md](uncertainties.md).
