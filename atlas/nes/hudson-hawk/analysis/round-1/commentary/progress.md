# Commentary progress

## Round 1, pass 1 (input: pass-001, all 262,160 bytes classified)
Status: names and comments cover all current source, and all 1,585 regions are reviewed. editorial_audit is
pending by design.

Layout of source/: game.asm includes symbols.inc (registers, constants, RAM), header.asm, bank0-7.asm and
chr.asm. **source/ is the master and has been edited by hand.** authoring/build.py and authoring/notes/ made the
first version and are now out of date: never run build.py over source/. After editing source/, run
authoring/review.py OLD_SOURCE_DIR [RENAMES] to refresh names, summaries and line numbers in review.json.

### Result
- 1,557 global labels, 868 local labels, 566 constants and RAM names. The toolkit's naming check reports
  none derived from an address. No routine or table lacks a comment.
- Code: all 13,979 instructions in banks 4-7 and the startup copies were read.
- Data read or viewed: room headers, exits, object lists, palettes, text, small tables, hitboxes, order lists,
  effects, slides, arpeggios, instruments. All 41 rooms were rendered from their maps, metatiles, attributes
  and tile banks; metasprites of banks 0-3 were rendered with every sprite tile bank used by their rooms.
  Bank 4 metasprites equal bank 0's.

### Second half of the pass: handoff gaps closed
- 42 operands were rebased from a neighboring symbol to the table or byte they really use, for example
  BikerStates+1, BallStepX+2, MarkerX+1, HighScores-3 and MapRowPtrs-2. Every indexed operand and every
  Symbol+N / Symbol-N operand in all banks was listed with its target address and checked. Bases that stay
  negative on purpose have a note at the instruction.
- 16 signed table words in bank 6 had been printed as ROM symbols (such as BuildBanner7+304); now numbers.
- The 55 shared branch targets named Routine_Branch were renamed by effect; 50 have their own comment.
- All 97 music patterns were decoded and read. Each ends exactly at the next structure, and the channels
  of looping songs fit together, except that song 10's first drum pattern is two frames short. Every pattern states which songs use it and its length. 87 are used, 10 are not.
- The seven bank tails were compared with all of PRG and CHR. See INV-01 in analysis/investigation.md.

### Not reviewed
None. All 1,585 regions are reviewed. Only editorial_audit is pending, for final acceptance.

### Names corrected from phase 1
- ObjectHitHandlers are ball-hit handlers, ObjectDefeatHandlers are touch handlers.
- ObjectTileClasses is the surface class of an object. TileActions* are now named after the probe that uses
  them. PlayerMoveHandlersA/B serve the rope and crawling.
- "Envelope" tables in bank 5 are pitch slides. The volume envelope comes from the instrument bytes.
- Bank 4 room 5 is an elevator; bank 2 rooms 2-5 are sewers. Palettes are split into background and sprite.

### Structure notes for the map (redirect)
- 0:$ABF1-$ABFB is an unused copy of a tile class table inside the attribute region (LEAD-004).
- Several regions hold two tables; source/ labels both parts, for example 4:$B8DA and bank 7 $EB16/$EB1E.

### Verification
commentary.py verify: byte-identical (verification.json). reading-after.asm was refreshed afterwards.
