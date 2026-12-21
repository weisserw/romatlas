# Static evidence: maze (8K banks 6/7) and space (8K banks 8/9)

Area `mazespace`. Context [6,7,14,15] for maze and [8,9,14,15] for space. Static only (no emulator).
Proposals are in `proposals-mazespace.json`: 172 items covering every unknown byte in banks 6-9
(14705 of 14705 bytes): 128 Data items, 44 Code items (1410 bytes). 158 items are high
confidence and 14 are medium (183 bytes). There are no residuals.
Scratch scripts (read-only helpers) are in `scratch/mazespace/`: lib.py (ROM/map/cpu helpers, codecheck,
layout chain parser), descent.py and space_lists.py (list-seeded descent for bank 8), build.py and finish.py (the generator).

## Method
- For each unknown range I read the commentary note, then checked it against the ROM bytes and the
  consumer instruction (abs-indexed reads, or immediate lo/hi pairs loaded into auxPtr/placementPtr/
  blockDefPtr/paletteSetPtr/obj*TablePtr). I bounded each range by the consumer's index domain or
  by the next established object.
- Formats were taken from the fixed-bank consumers: LoadObjectTemplate $ED7D and its bank-8 copy $83F3
  (16 bytes, bytes 2-7 unread), DrawObjectSprites (layout = [count, 2 unread bytes, count x tile/attr/dx/dy]),
  SpawnObjectFromTable (3-byte records), BuildColumnBuffer block maps ([h,w]+h*w), placement lists
  ([row,col,block]..., $FF).
- Sprite-layout areas were parsed as chains (count 1..40, bytes 1-2 a $8000-$BFFF word). Each chain
  ends exactly at the next established object:
  maze $96C5..$9A3D (24 layouts) -> block 3 map; $9C1E..$9F1B (15) -> Maze_BgTiles; $A36C..$A4B1 (15) ->
  Maze_SpriteTiles; space $9830..$9C76 (42) -> block 0 map. Every pointer in the frame tables, type sprite
  tables and templates lands on a layout start in these chains.
- Block maps were checked by walking the block-definition tables. Maze blocks 0-9 tile $9A3D..$9C1B,
  plus $8F01..$8F37. Space blocks 0-2 are at $9C76..$9D60 and blocks 3-63 tile $B357..$B92E exactly.
- Placement lists were walked record by record. Maze: $B218..$BA4D, 38 lists, all block ids <=9.
  Space: $ADE7..$B229, 22 lists, all ids <=63.
  For the maze, the targets of Maze_LevelWallLists ($A652, read at $95C1) cover 31 lists; $B218 is entry 0
  (also loaded at $95B1); $B22B is loaded at $9688. That leaves 5 unreferenced lists $B95C-$BA4D.
  For the space, the 33 Space_ScreenPlacementPtrs words are exactly the 22 list starts.
- Maze level records: all 32 pointers are $A6D2+78n (last $B044), so referenced records end at $B092.
  Records 32-36 ($B092-$B218) have no pointer but match the same layout (bytes $14-$19 = 00..05 in all 37,
  junction-code bytes <=15 = the Maze_JunctionExits domain).
- Bank 8 handler code: I seeded a recursive descent only from words in the handler lists named by
  Space_TypeHandlerLists ($85D0, 27 types). Each list ends at the first byte that is known/decoded code or
  another list start. This was iterated to a fixpoint. Result: 486 instructions / 1173 bytes in 16 runs.
  No illegal opcodes or BRK, no overlapping or misaligned instructions, and every run ends in RTS/JMP.
  JSR/branch targets are established Code or other decoded handler entries ($8B97, $9136).
  The lists and runs alternate exactly, with no gaps, through $8B5E-$8BF3, $8C26-$8D1D, $8D68-$8E05,
  $8F4F-$92FE and $933B-$936F.
- Code items were tiled with codecheck: legal opcodes, exact end, branch targets inside or on Code,
  last instruction RTS/JMP. "Unreferenced" means no JSR/JMP operand, list word, abs-indexed read or
  immediate pair was found in banks pair+14/15. It does not mean dead code.

## Maze notes (banks 6/7)
- Dispatch/data tables have consumer-indexed bounds: $801D (7 words, modeStep 0-6), $829F (5),
  $8374 (34 spawn pointers, lowest target $83B8; 31 x 24-byte tables to $86A0), $86A0 OAM slots (ptr set
  $830C), $86A8 (12 list pointers; abs base $86C0 follows), $86C0/$86CC hit boxes, $86D8 palettes (ptr $82FC),
  $8708 scores ($919B), $8714 type sprites (ptr $8304), $88EA (dir*4), $8997, $89C2/$9024/$9064
  (index ((n&mask)|dir)*2, 32 words each), $8B13, $8B80/$8B88, $9404-$942B (4x5 words), $95F8/$95FE/$9605
  (6+7+16x8). The handler word lists $82B2, $8751, $8A02, $8BC7, $8BFC, $9122, $922E/$9240, $92AA/$92B8 and
  $9556 all end at their own first handler, and every word is established Code.
- Templates: $82D2 and the item records $9469/$947C/$948F are 16-byte templates followed by 3 zero bytes.
  $82E5 is a one-sprite layout; its bytes 1-2 are self+3.
- Maze_ItemTemplates $9104: the reachable domain is words 0-3. Words 4-9 are kept in the table on pattern
  continuity (see rejected). It is followed by 5 x "01 02" with no reader (generic, medium).
- HUD list $8E67: 7 records, $FF at $8E7C, $FF pad to $8E80. Palette sets $8EA9 (5 sets, the 4th byte
  unread). The $31 at $8EA8 is unread. Maze_LevelPaletteIndex $8ED9 (40 bytes, values 0-4) ends at the block 9 map.
- Unreferenced code: $8009 (4th entry stub), $81FF, $8CDF, $8CF0, $8DAC, $8DBC, $8DE6. The 4-byte OAM
  records $8DB8 and $8DC8 are read only by the unreferenced routines. Stray RTS: $820B, $8350, $94F2, $950C.
- Generic data: $8F37 (0B 0C 12 13), $8FC8 (01 00 02 04 03, an opposite-direction pattern but no reader),
  $9C1B (01 01 D9, shaped like a 1x1 block map but no block definition points to it). Each contains illegal opcodes or sits between data objects.
- Bank 7: $A36C layouts (unknown part to 58384), the records and lists described above, and the frame list
  $B218 (6 records + $FF = 19 bytes).
  Conflict note: the final unreferenced list's $FF at $BA4D (phys 64093) is byte 0 of the existing
  Static $FF-fill region 64093..65520 (both Data).
- Existing-region observation (not changed): the Static region 58561..60162 is described as a 100-tile
  CHR block (Maze_SpriteTiles count byte). Its copy length also spans Maze_LevelWallLists ($A652) and
  Maze_LevelRecords ($A692..$AAF1), so those bytes are used both as copied tiles and as tables. Only the first 26 tiles look like graphics.

## Space notes (banks 8/9)
- Tables: $8017 (7 mode handlers), $826B, $85C0 OAM slots ($8556), $85D0 (27 list pointers), $8616/$8631
  hit boxes, $864C palettes, $86B8 scores, $86D3 sprite pointers (27 words end exactly at list $8709). These
  27-entry parallel tables fix the type domain at 0-26. So $8606-$8615 (16 bytes, no reader, not pointers)
  is proposed as generic data (medium). This answers the handoff's "non-self-bounded" $85D0 question: the
  table is bounded by the hit-width base $8616 plus the type domain. Inside it, lists $8B5E, $8C7B and $90C0 end where the next list begins, not at handler code.
- Direction tables: $885D/$886D (dir&7)*2, $88B0/$88B8, $89D0/$89D4, $8A47, $8F1C/$8F2C; frame tables
  $917C/$91CF (frameCounter&6), $923F (objWorkC*2, bounded by list $9249), $94A0 (&3).
- Templates: $834A (+ layout $835D), $83B8 (18 zero bytes, 16 read), $8F3C (shot, #$8F3C at $8E4C),
  $94EC (camera, #$94EC at $9442, + layout $94FF, which is also TypeSpritePtrs[7], + 1 zero byte).
  $8DE8 is an unreferenced template-shaped record (layout $9A22, velocity $003C), medium.
- $8FFE is TypeSpritePtrs[16]: a blank 4-sprite layout. Its 4th entry's dx/dy would be the first word of
  list $900F (shared bytes). The item is bounded at $900F (medium).
- Unreferenced handler-list-shaped data: $9373 (8 words) and $9388 (9 words). They are not in the 27-type table.
  The RTS bytes $9383-$9387 and $940A/$940B are named only by these lists (Code, medium). $941C (RTS) is
  named by the referenced lists $8B5E/$90C0.
- Unreferenced code: $8122, $8CF5 (timer/state handler shape, JSRs to established $8453/$84A9/$852B),
  $936F, $941D, $94A8, $95F2, $9606, $9617, $96E3, $970D. Stray RTS: $8599, $85B3, $85BE
  (after JMP $8566, matching the fixed-bank $EF22 pattern) and $8D1D.
  Generic data: $8A37 (16 zeros), $94A4 (14 1E 28 3C), and $96EF (read only by $96E3).
- Bank 9: placement pointers 24-32, list fragments, block-def fragments, $B33F ($30, unread) + colour sets
  ($B340 = paletteSetPtr at $95B6), block 4 map, block maps 8-63, Space_ScreenSpawnPtrs (34 words, see
  rejected), and $B972-$B9A1. The last is 48 bytes of record-shaped data below the lowest pointer $B9A2 with no window reading it (medium).
  The spawn tables $B9A2-$BCDD are overlapping 30-byte windows (slots 0-9, CMP #$0A at the spawn routine).
  Conflict note: the window at $BCC6 reads $BCDE-$BCE3 from the existing $FF fill (empty records).
- Already handled by the parent and not touched: Space_LocalStreamTable $956B (phys 71035..71038) is data
  that the current map decodes as Code. It needs reclassification by the parent; it is not in my unknown ledger.

## Residual reasoning
There are no residuals. In every remaining small unknown, code versus data was settled by illegal opcodes,
uniform runs, a position between two consumer-bounded data objects, or a clean tiled decode that ends in RTS.
Medium items are ones where the role or bounds depend on pattern continuity or the absence of a reader;
their kind (Code/Data) is not in doubt.
