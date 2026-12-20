# Round 1 redirect report

Input: `pass-001` (131,088 of 131,088 bytes classified) and the reviewed commentary. No map, source or toolkit file was changed.

Files: `proposals.json` (labels, comments, source corrections), `experiments.py` (runtime tests). Reusable tools: `analysis/tools/drv.py`, `check_unpack.py`, `challenge_types.py`.

## Results
| Question | Result | Basis |
|---|---|---|
| L2: player 3's buzz | A or B on pad 1 selects player 3. Contestant 2 uses pad 2, also for entering a name | Natural run |
| L1: low-score wager | The screen prints the text at $A9B6. $B24B is never reached by a pointer or by chained printing | Natural run and reference search |
| L4: topics in banks 2 and 3 | RAM equals the static decode: 2 natural clues, 6 natural names, 21 of 21 patched topics | Natural and patched runs |
| Final wager overrun | After player 3, $A4 and $A5 become $80. No effect: $A5 has no reader; $A4 is read only while wager screens are built, and the winner screen rewrites it | Patched run to the winner, and static reads |
| Computer wagers | Finished before the overrun. The leader (contestant 2) bet a quarter; contestant 3 bet half | Same run |
| L3: expressions 9 and 10 | Never selected for portrait 6. Expression 10 belongs to portrait 3 | Static writers |
| L5: code with no caller | No route found; see below | Static search |

## Unreferenced items (L5)
The only indirect jumps use FarPtr ($07), FrameHandler ($05), the expression table and the sound command table. No code pushes an address and returns to it. Table words, split immediates, operands and far-call selectors were searched in each bank.

- **Code with no caller**: $837B, $90EB, $90EC, $928D, $A4E0, $B0F9 and $B978 in bank 0; jump-table entries $801B and $8039, and $8085, in bank 1. Each ends in a return or jump, or joins known code at an instruction boundary. They remain Code. This is not proof that they are dead.
- **$C22B**: portrait 5's missing expression 2. It uses tiles $2A-$34 and $40, the gap between expressions 1 and 4. The list uses expression 1 in its place.
- **$83A3 (9 bytes)**: three rotations of 15, 28 and 22, like the border table before it. An unused fixed-colour version is likely.
- **$BC97**: value $8E, unexplained. The earlier idea that it ends the tile range is wrong; the range ends at $B7.
- The last byte of MiniTextIndent ($F11D in bank 1) is also never read.

## Classification challenge
No misclassified byte was found.

- All 306 code regions end on instruction boundaries. Every branch and call lands on a known instruction. Five regions end in a conditional branch before data; all five branches are always taken.
- Code-like runs of five or more instructions occur only inside portrait and font tiles, run-length tiles and packed topic data. None starts a region, and the longest is ten instructions.
- The tile scripts were decoded again. Several request more tiles than their stream holds and run into the next one, but every boundary matches the start of another stream.
- Padding is uniform $00 or $FF, and no reader reaches it. Text regions are readable or decode fully.
- The label table in the commentary handoff is correct. It concerns names, not types.

## Commentary challenge
The comments for all code regions were read against the instructions. Banks 2 and 3 hold copies of bank 1's decoder, confirmed by comparing instructions. Sixteen corrections are in `source_corrections`. The main ones:

- `DrawBorderAttributeRow` draws tiles, not attributes.
- Six ROM pointers are still raw numbers in split immediates. The checker does not look for these.
- There are eight attribute scripts, not nine.
- `ShowResponseFrame` prints the response on most frames, not only the first three.

## Game behaviour found
- A score of -$10,000 is shown as -0, because the ten-thousands digit is lost (patched run).
- Answer checking uses only the first 28 typed characters. The longest displayed response is exactly 28.
- A long clue can push the slowest easy computer delay past the no-buzz limit (static reading).

## Coverage
Instructions fetched: naturally 2,387 to 3,943, and including patched runs 3,341 to 4,352, of 8,073. Bank 2 went from 0 to 204 of 249, all natural. Another 21 regions are now fully fetched and are listed in `provenance_updates`.
