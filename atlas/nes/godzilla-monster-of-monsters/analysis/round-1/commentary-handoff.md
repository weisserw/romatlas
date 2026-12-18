# Round 1 commentary handoff

Input pass-001. Source: commentary/source, reading copy commentary/reading-after.asm.
Result: byte identical; `commentary.py audit` passed with 1688 regions and 2461 units reviewed.

## How to edit
- commentary/source is generated. Edit commentary/notes/*.txt, run `sh commentary/tools/check.sh`,
  then `python3 commentary/tools/review.py`, `commentary.py read` and `commentary.py audit`.
- The map in analysis/state.json was not changed; names exist only in the commentary tree.

## Coverage
- Banks 0-4, 6, 7: all live code read, every routine and table named and commented, every branch target named.
- Bank 5: sky strips, title and story pictures, macro sets of the eight duels. CHR: 32 pages described.
- Documented by format only: music streams, sprite records, tile patches, tile macros, level columns.
- Stale tails repeat the live names with the prefix StaleBankN_.
- Operands still showing a hex number: 5 in live code (3 in bank 0, 2 in bank 2; all "Table-$nn" forms) and 32 in stale code that point outside their tail and carry a note.

## Facts new in this phase
- Level number = difficulty group * 8 + terrain. Terrain 7 is the headquarters stage: rock towers in group 0, the battleship in group 1, living rocks in groups 2-4. Terrains 5 and 6 share the machine map.
- Bank 5 $81F2/$81FA is the planet sky table (words at $8004/$8006), not macros; $81E8 is the title picture and $81EA-$81F0 the four story pictures.
- Run-length screens: control bit 7 set repeats the next byte, clear copies literals. Checked by rendering.
- Ending: picture, rolling epilogue, cast roll, closing title; then it stops for good.

## Misclassifications
None found. Region boundaries need no change.

## Leads for redirect
1. Playable Anguirus and Rodan: code and sprites tables exist; force $0127 = 2 or 3. Entry for Rodan at 7:D99A looks stale. CHR page $0C is named only there.
2. sceneExitFlags ($05) bits 0, 4, 5: exit requests without a located setter, like debug keys.
3. Unused screens: 3:9CB1 end page, 7:F96A credit screens, 7:DCEB staff roll (needs video setup by its caller).
4. Probable bugs, read statically only: 2:9450 calls service $FC past bank 4's table; 4:9A51 branch never taken; 2:8556 searches one object slot too far; Varan and Gezora ignore their random number; 1:9C60 bullet registered as a hitter.
5. Sound commands $9A/$9B point into the instrument reader.
6. Still not demonstrated in play: natural level clear, planet change and ending.

Open meanings: commentary/uncertainties.md.
