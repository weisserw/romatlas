# Round 1 commentary handoff (second pass)

## Scope
All 922 regions of the phase 1 map: 18,938 opcodes in banks 0-8, 10, 12, 14 and 15, and all data. The first pass named everything and commented every named routine. This resumed pass explains the inside of the longer routines. No disassembly or redirect work was done.

## Checkpoint
- Input map: maps/pass-002.json = maps/current.json = analysis/state.json, sha256 dbe6918f20f678931d477da6defca4680e9991b97fef61cf1150ee5824ee6d4f (unchanged)
- commentary/source/game.asm: sha256 03deb48d927fe7cf4a864dfba1accca9cb2de1d533a49e54801838d1511db7aa
- commentary/reading-after.asm: sha256 c6425fdee44ce15f7ae35b049dd5987c1f77c70975882d4e368317852e8b4e5b
- input/game.nes: sha256 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3 (unchanged)
- commentary/notes/ holds the text; tools/annotate.py applies it (see commentary/progress.md).

## Verification
commentary.py verify: byte_identical true for the source hash above. review.json: 922 regions and 564 units reviewed, and every source line it cites is a label or region header. editorial_audit is pending; the final audit was not run. The toolkit naming check, called on its own, reports nothing. All statements are static readings; nothing was run in the game.

## What was added
- About 770 notes and operand names in all 13 code banks. They give the algorithm, units (speeds are signed 8.8 pixels per frame), window sizes, state meanings, timers, table layouts and the reason for branches.
- Gap tool: `comment_gaps.py 45` went from 124 runs / 8416 instructions to 11 runs / 572. `comment_gaps.py 20` still lists 308 runs / 8745 instructions.
- Symbols: about 1550 immediates are symbolic, about 3110 numeric (3260 before). New groups: object slots, FLAG_SET, clinging side, special areas, split modes, strip type, slope kind, black fade level, more animations. The numeric rest is speeds, offsets, tile and colour numbers, bit masks for position arithmetic, frame counts and zeros.

## Corrections to the first pass
- Sound: bit 7 of an effect's priority marks a self-restarting effect, not a waiting one, and no sound uses it. A fade command during a fade does change speed and direction. The countdown gate belongs to the triangle, not the noise channel. The triangle "volume" is a note length.
- The status bar is uncovered from below; it does not slide. windowRise is now barHiddenLines.
- Split modes: mode 2 writes both nametables in part, mode 3 and modes 5 and up only the second.
- Room exit flags are bits 4, 5 and 6, not 5, 6 and 7.
- Staff roll runners move along X, not Y. Two slanted ceiling tiles had their sides swapped.
- Smaller speed, timer and condition errors for the mole, crab, fish, bee, squirrel, wall climbers and cloud camera.

## Runs left without notes on purpose
The 11 runs of 45 or more each follow a comment that states what the run does; the code then carries it out plainly.
- Placement and record copies: Flame_Init, PenguinRain_Spawn, PenguinChick_Spawn, Fireball_Spawn.
- Pad and drift branches named by their labels: Gorilla_Update, Nemo_StopX (air and water).
- Repeated tile tests: Mole_MoveAndCollide, RollingEgg_Move.
- Copy loops: Nmi_StripSplitTwo, Map_ColumnBlocks (two).
Of the runs of 20-44, those of 33 and more were read again at the end; the shorter ones were read only during the bank passes. They are mostly spawn routines, left/right mirror code, tile probes and 16-bit sums.

## Apparent mistakes in the original
The manta ray claim is confirmed from the bytes: the four BCCs at 4:$BB83, $BB89, $BB8F and $BB95 all go back to $BB6E, so only the fifth vector is used. Penguin rain, bat, king orb and frog also stand. New: the manta star never releases sprite group 2; sprites are drawn one pixel lower when the carry of the X subtraction is set. Details: commentary/uncertainties.md.

## For the map
- 15:$E743 `jsr $B7CF` runs with bank 8 mapped (mouse hammer), so its target is 8:$B7CF. The phase 1 walk resolves it to bank 7. Bytes are unaffected.
- Stage data is read at $8000, so its upper parts have CPU addresses $9xxx, not $Bxxx.

## Remaining gaps
No unread range. Music is not transcribed and stage layouts are not described. Unsettled meanings are in commentary/uncertainties.md.

## Possible redirect questions
1. Does every manta ray dive in play use the fifth vector? Trace 4:$BB6E-$BB95.
2. After a manta star burst, does groupCount+2 stay above zero until the stage ends?
3. Can sounds $0B, $13, $1D, $1E or object types $0E, $4E, $4F be reached by a computed value?
4. Which colours does PaletteTask_Forest cycle on screen after screen 8?
