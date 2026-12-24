# Commentary uncertainties

Physical addresses are bank:CPU. Everything here was looked at; what is missing is evidence, not reading.
Runtime results come from the two redirects (analysis/handoffs/r1-redirect.md and r2-redirect.md, scenarios S24-S38) and from a few measurements in the final audit (editorial-audit.md). Each one says how the state was reached:
- **natural**: controller input or idle only
- **edited**: RAM was changed, for example by a warp, a poked value or a refilled life bar

## Meaning not settled
- Kana tiles (CHR $42-$43) are loaded with the font, but no English text uses them. That they are left from the Japanese version is an inference; checking it needs that version.
- Characters B-F are named by letter. The dialogue gives a name only for the first (Flip). The US manual names none of the others, and Hardcore Gaming 101 says Flip is the only stage character with a name. The Flower Garden message mentions a friend, Oompi, who lives under the water. Character D stands in Night Sea and may be Oompi, but nothing confirms it, so the letters stay.
- Songs and effects are split into tracks, commands and notes from the driver code. Names follow where the code plays them; the music itself is not transcribed.
- Stage maps are laid out by format (tiles, blocks, screens). The level design is not described.

## Present but unused (from the code and the tables)
- Sounds $0B, $13, $1D and $1E cannot be requested. Every Sound_Queue call loads a constant except the one that reads StageMusic, and none of these numbers occurs. What they were meant for is unknown. Decoded from the driver and played through the sound queue (edited):
  - $0B: a looping tune of 1024 frames for two squares and triangle
  - $13: a short rising chirp with noise, 18 frames
  - $1D: a long falling whistle with noise, 51 frames
  - $1E: a slowly falling tone over steady noise, 53 frames
- Object types $0E (UnusedStrike), $4E (sinking platform) and $4F (spare platform) are never created. $4F would become an ordinary vertical platform, because Platform_Create has no case for it.
- Object type $35 (flame pointing right) has complete code, but no stage places it.
- Nine sprite shapes ($0E, $18, $1A, $1B, $20, $22, $8A, $8B, $91) are named by no metasprite. Shapes $2A, $6B, $76, $7C and $BD point to the end of the lists.
- 10:$9632-$9635 look like the last two tile pairs of animal frame $4B, whose header counts 13 sprites while its shape has 15 places.
- In PaletteTask_NightmareSlow the test for stage 9 never succeeds; only stage 8 starts that task.

## Code that looks like a mistake in the original
Confirmed in the running game:
- Manta ray, 4:$BB83, $BB89, $BB8F, $BB95: all four BCC instructions go back to $BB6E and draw a new random number. Only the fifth vector of each list is ever used. After a failed draw the start X becomes camera X plus 0, 5, 10 or 15, so about one dive in five keeps the start X that was chosen first. Edited: 120 of 120 poked random states took the fifth vector and 19 kept their start X. Three dives after a warp to the boss used the game's own random numbers and agree.
- Manta ray star: the burst moves the object from group 2 to group 3, so groupCount+2 is not lowered when it goes. The sprite page of group 2 then stays reserved until the counts are cleared. Edited: the count rose to 20 with 1-3 objects of the group alive.
- Bat: only the low byte of the vertical distance is negated. A bat below the player therefore flies down, away from him. Edited: seen with the player 40 and 80 pixels higher.
- KingOrb_Update .aimDown stores the high byte of the distance (0, the value of DIR_LEFT) in objFacing. An orb thrown down to the right is drawn facing left; its motion is right. Edited: 5 of 5.
- Sprites_DrawObject adds the Y offset without clearing carry. An object is drawn one pixel lower while its origin is right of the view's left edge than when it is left of it. Edited.
- Penguin rain: the index is 1-8 plus 0-3. Index 11 reads the opcode after the table ($BD) as an X offset, which is a normal position on screen. Edited: the window number was poked, so how often it happens in play is not known.

Read from the code only, not tested:
- Frog_HorizontalMotion .checkPad tests two variables, but both outcomes continue at the same place.
- Eyeball_Spawn counts its group twice. No effect was found: the eye dropper is placed only in Nemo's House, where the page never changes.
- Flame_Init marks the burst of a manta star as placed, with a placedIndex that belongs to an earlier object.
- stripCount is written and never read.

## Other behaviour seen in the game
- Status bar during a message: covered from the bottom up, uncovered from the top down. Natural (Right held).
- Night Sea water uses CHR banks $0C, $10 and $12 in turn. Seen from an unedited idle snapshot.
- The toy train wheels use banks $16, $18 and $1A. Edited: after a warp.
- PaletteTask_Forest colours a waterfall as high as the screen. Edited: after a warp.
- Staff roll: 14 pages, then the words The End fade in and every task stops. There is no return to the title; nothing changed in 1500 idle frames or after Start, A and B. Edited: the task was started by a poke.

## Driver features that no sound uses
- Effects with bit 7 set in the priority byte would restart themselves and could be bent in pitch. All effect priorities are below $80, so fxQueued, fxBend and command $F7 have no audible use.

## Never seen running
- The spawn entries of types $4E and $4F (PlatformSinking_Spawn and PlatformSpare_Spawn, 14 bytes together). The other 382 of 384 code regions have run at least in part.
- 3,752 of the 18,938 opcodes, 1,065 of them in bank 14. These are branches inside routines that did run, or ran in part. Comments on them come from reading the code only.
- Some intervals were counted from the code and not measured: the king's orb (121 frames) and the line numbers of the status bar split.

## Bank context
- MeleeHit_Create (bank 15) calls Block_Smash at $B7CF only for the mouse, whose code runs in bank 8, so the target is 8:$B7CF. The map has it as a separate routine with that bank. Seen running with bank 8 at $A000; edited, the mouse form was poked.
