# Round 1 commentary handoff

**Scope:** the whole classified source: header, banks 0-6 at $8000-$BFFF, bank 7 at $C000-$FFFF. Remaining ranges: none.

**Verification:** toolkit commentary verify gives byte_identical true. The reading copy is refreshed. The final audit was not run.

**Readability:** all routines and data tables have a name and a comment; all branch targets, RAM variables and object fields used in operands are named. Shared scratch RAM has routine-local names. Weakest parts:
- Graphics, maps, metasprite and music data are described by format, not item by item.
- Sprite ids are mostly plain numbers.
- Enemy names are ours, based on behaviour and still pictures.

**Method:** names and comments were written by hand from listings (commentary/notes). Scripts substitute symbols, check operands and copy the comments into review.json (1128 entries, 1409 units).

**Corrected:** B fires and A uses the power meter; gameplay.md had it reversed.

**Unresolved meanings:** see commentary/uncertainties.md.

**Questions for redirect**
1. 5:8220 and 7:EF6D: is there any evidence for the two lone $60 bytes beyond "could be RTS"?
2. Are the 14 entries without a caller, the three sine tables without a reader and state 4 of type $79 ever used? Check computed jumps and pointers.
3. 5:ADA8: does a stage 6 hatch ever get drawn across the bottom of the nametable, so that the write to $14xx happens? A write watch on PPU $1400-$14FF in stage 6 would show it.
4. 6:B354: do hunters from hatches start with headings 0-3 in play, as the code says, and not with the unread values in HunterHeadings?
5. What is type $51 (6:AA1B) for? Compare its spawn positions with the stage 5 map.

**Possible map refinements:** commentary splits several "table" regions into separate tables (7:D333, 7:DBC5, 7:E8D9, 6:A9FA, 6:9294, 5:ADE4 and others). The boundaries are the labels in commentary/source.
