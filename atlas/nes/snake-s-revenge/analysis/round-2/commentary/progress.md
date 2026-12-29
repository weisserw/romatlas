# Commentary progress

Round 2, on the classification of pass-002. Status: complete. Unread code: none. The round 1 state is kept in analysis/round-1/commentary.

- Overlay, names, notes and review credit were carried over by physical range; only the 27 or so records that the new classification touched were written again.
- Code: 1,600 of 1,600 regions named and commented; every branch label is named. Data: every table named, with its format. 1,778 members of uniform families are reviewed by format only.
- review.json covers all 4,257 regions. editorial_audit is pending.
- Verified byte-identical on a fresh build (verification.json); reading copy refreshed.

## New in round 2
- Wrong statements corrected: status bits (drawing and moving are separate), weapon mask index, door cards, cable car, headings, raster split modes, briefing texts, the searchlight alarm, rocket and thrower guards, objects after closing the menu.
- Constants for status, flag, alarm, event, boss, area, facing, split, shot, item, story and ownership values; the disassembly spells them out.
- Three kinds of generated remarks, computed from the code and tables: `-> X` beside a stored step number, `goes on in X` and `if the branch is not taken, the code goes on in X` at the end of a region.

## How it is built
Edit commentary/overlay, never commentary/source.

- `python3 commentary/overlay/build.py build` writes commentary/source; `review.py` does the same and fills review.json; `build.py gaps -q` lists missing names; `build.py dump BANK START END` prints a compact listing.
- regions.txt holds the address-based labels that the family rules read; phase1-state.json stays as prepared. After a new classification, renew regions.txt.
- bankN.txt, notes.txt: names and notes. symbols.txt, scoped.txt: variables and constants. enums.txt: which constants belong to which variable. families.py: uniform records.

Conventions: objHeading 0 left, 1 down, 2 right, 3 up (side view 0 left, 1 right; gyrocopter 0 down, 1 up); playerFacing 0 up, 1 right, 2 down, 3 left; SideExits high nibble right, low nibble left.
