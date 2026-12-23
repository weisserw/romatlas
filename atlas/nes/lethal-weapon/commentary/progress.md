# Commentary status

All classified source is commented and reviewed: 588 of 588 regions and 279 of 279 code units, physical offsets
0-262159. The final editorial audit is done and recorded in review.json. The source assembles to the original ROM byte
for byte (commentary.py verify and audit).

## Files
- source/game.asm: the complete listing. ram.inc, hardware.inc and constants.inc hold the symbols; layout.cfg
  is the linker script. Binary tables, maps and patterns are included from a local copy of the ROM.
- review.json: one entry per region, one unit per routine with its offset, bank context and source line, and the audit notes.
- uncertainties.md: meanings that remain open or inferred.
- reading-after.asm: the same source with the includes expanded.
- The source is rendered from ../tools/notes by ../tools/apply_notes.py. Edit the notes, then run ../tools/check.sh.

## Coverage
Every routine has a descriptive name and a purpose comment. Longer routines have notes at each stage and at
steps that are hard to see: 16-bit comparisons, values kept in the carry flag, tables read with an offset, bank
changes and shared exits. Data blocks state their format and reader. Maps, tiles and song phrases are described by
format, not entry by entry.

## Behaviour worth knowing
- Nearly everything runs inside the NMI. Sprite 0 has one opaque pixel, over the weapon icon; its hit splits the picture.
- The script's parameter fields have several meanings, chosen by the handler of the record.
- The kill score tables hold thousands and hundreds; the last two zeros of the score are fixed tiles.
- $05DA is the hostage's slot, or the interval of the bombs in stages that have them.
- Destroying a bomb during its first picture costs 32 health but still scores. Killing the hostage resets the score to zero.
- An enemy grenade at rest can be picked up during its 112-frame fuse. A player who has used the continue does not see the credits.
- Pattern banks 29 and 30 hold 8 KiB of an older build of the fixed program bank. Bank 3 holds an unused early
  draft of the gardens stage. Neither is used.
- Enemy types 4, 14 and 15 and sound effects 0 and 9 exist in the tables but never occur. No song phrase in use has a slide.

## Flaws in the original program
- The volume envelopes of music and effects send the sustain stage to the release code.
- When both partners are down, the game state advances twice and the fade-out is skipped. If the last health is lost in a
  pit, one timer and frame phase in twenty passes the end of the state table and hangs the game.
- A lost carry hides the top sprite row of one picture for two frames when Riggs falls into a pit with the gun out.
