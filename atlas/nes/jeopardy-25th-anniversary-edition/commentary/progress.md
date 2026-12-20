# Commentary progress

Status: complete for map checkpoint `pass-003`. The source covers the whole ROM image: 774 regions, of which 306 are code with 8,073 instructions in banks 0-3. No range is pending.

- `source/game.asm` is the maintained source. Edit it directly; never regenerate over it.
- Every code region has a purpose comment. Branches, calls, RAM, registers and ROM references use symbols.
- All map labels appear in the source under the same names.
- `review.json` has 774 reviewed entries and 847 reviewed units.
- The source rebuilds the ROM byte for byte, the commentary audit passes, and `reading-after.asm` is current.

## Passes
1. First pass, from `pass-001`: read and named all code, explained the data formats, and replaced raw addresses with symbols.
2. Second pass, from `pass-002`: corrected 17 known mistakes or omissions, made 12 split ROM pointers symbolic, and cut numeric immediates from 1,449 to 791. Every bank was reread for vague or wrong comments.
3. Third pass, from `pass-003`: region boundaries were unchanged, so earlier work was carried over by physical range. 87 regions changed.
   - Applied 30 corrections to names and comments. Five data blocks have new names: `TileDimExclamation`, `TilesBoardFooter`, `TilesBoardValues`, `TilesBoardTitleBottom` and `GlyphsBoardTitleTop`.
   - Explained the raster waits on the setup, contestant and title screens, and the extra second at zero in every countdown.
   - Added notes to 53 data parts that had only a label: 26 topics, 12 portrait parts, 13 sound effects and 2 silent song parts.

Open meanings: [uncertainties.md](uncertainties.md). Review notes: [editorial-audit.md](editorial-audit.md).
