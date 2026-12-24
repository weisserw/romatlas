# Editorial audit, round 2

Input: `maps/pass-004.json`. The machine-readable record is `editorial_audit` in `review.json`.

## What was read and how
| Part | Reading |
|---|---|
| Banks 9, 14, 15, 17-19, 22-24, 26-28, 30, 31 | all code and comments; data tables by their first rows |
| Bank 13 | first part as a difference against bank 26, the rest like the banks above |
| Banks 16 and 25 | read once; the copied parts (from banks 24 and 22) checked as copies |
| Banks 20, 21, 29 | all code and headings; metasprite, offset, animation and frame records by label, heading or first rows |
| Banks 0-8, 10-12 | headings and notes; the contents are data blocks |
| CHR | the 128 page descriptions; the pages themselves were not viewed again |
| `ram.inc`, `constants.inc`, `game.asm` | through their notes and header |

After the fixes the source was searched for the known kinds of defects. It was not read a second time from the top.

## What was fixed
- About 160 "Like Samson_X" comments now say what the routine does. "Same code as Samson_X" stands only on the 109 routines where a comparison of the code showed it.
- Raw numbers became constants where the use proves the meaning: probe offsets, shot request flags, sprite attributes, player states, palette table addresses.
- Names from unrelated code were removed from leftover remnants and copied banks; their operands are plain addresses with a note.
- Generated headings of jump tables were reworded; placeholder and empty comments removed.
- Wrong or too strong statements were corrected after checking the code, for example ceiling and soft-ground damage, wall jumps, hovering, the boss pull, and the creator of the falling balls.
- `game.asm` states once that names of enemies, bosses, stages and sounds are descriptive, not official.

## What the audit does not show
- `commentary.py audit` checks inventory, review marks, symbol names and the rebuild. It does not judge explanations.
- `apply.py` sets a region's review mark when a name, a description and named branches exist.
- Few descriptions were checked in the running game. Many animation numbers, timers and positions are still plain numbers.
- Open points: `uncertainties.md`.
