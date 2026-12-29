# Commentary progress

Round 4, on the classification of pass-004 (same ranges and kinds as pass-003, six new labels). Status: complete, final editorial review done (editorial-audit.md). Unread code: none. Earlier states are in analysis/round-1/commentary, analysis/round-2/commentary and analysis/round-3/commentary.

- Code: 1,600 of 1,600 regions named and commented; every branch label is named. Data: every table named, with its format. 1,778 members of uniform families are reviewed by format only.
- review.json covers all 4,257 regions. editorial_audit is reviewed.
- Verified byte-identical on a fresh build (verification.json); reading copy refreshed.
- All source names equal the labels of maps/current.json.

## Round 4
- The six new labels are used in names, inner labels and comments. 4:A476 and 4:AF99 name the button letters B and A, checked in the tiles.
- Second reading: 150 comments with a checkable claim, drawn at random (banks 0-7: 8, 50, 7, 15, 35, 8, 14, 13) from 1,937 found by a word search. Each was tested against the instructions, with callers, tables and timers where needed. Two were wrong: 6:AEA5 (all doors open; only the first one does) and 4:A482 (two weapons in every step; the last two steps draw one).
- The mistake in 6:AEA5 was in the summary of a scene, so that whole group was read again: cut scenes and gameplay states, doors, colours and fades, descriptions of pictures, quoted texts. Here 37 more comments were corrected or made more exact, most of them in banks 3 and 6, with one pattern table note and five constant names. The rate in this group was much higher than in the sample.

## Claims checked in round 3
Every hand-written comment of all banks was read beside its instructions. "With a claim" counts the comments that state a number, bound, duration, condition or list; the count comes from a word search over the overlay, the check itself was done by reading. "Corrected" counts the places whose text changed, including about 45 where only the description of an object changed.

| Bank | Comments read | With a claim | Corrected |
|---|---|---|---|
| 0 | 141 | 101 | 8 |
| 1 | 842 | 506 | 114 |
| 2 | 116 | 78 | 10 |
| 3 | 273 | 162 | 15 |
| 4 | 342 | 211 | 34 |
| 5 | 108 | 83 | 16 |
| 6 | 407 | 235 | 22 |
| 7 | 439 | 277 | 24 |
| Total | 2,668 | 1,653 | 243 |

Six more corrections are in the notes of symbols.txt (music of the base and of the shaft, touch, forced doors, the ambush) and in the note of pattern table 22.

Afterwards about 80 comments, picked at random, were read once more. One was still wrong (4:AF99, with its caller) and is fixed. A few wrong details must be expected to remain.

Typical mistakes found: branches read the wrong way round (SideExplosionBurn, RestoreCheckpoint, GateBChangePlace), limits off by one or one slot too many, durations, X and Y exchanged (AngleToVelocity), "opens all doors" where only the first door of the list opens, and object descriptions that the pictures contradict.

## How it is built
Edit commentary/overlay, never commentary/source.

- `python3 commentary/overlay/build.py build` writes commentary/source; `review.py` does the same and fills review.json; `build.py gaps -q` lists missing names; `build.py dump BANK START END` prints a compact listing.
- regions.txt holds the address-based labels that the family rules read; phase1-state.json stays as prepared. After a new classification, renew regions.txt.
- bankN.txt, notes.txt: names and notes. symbols.txt, scoped.txt: variables and constants. enums.txt: which constants belong to which variable. families.py: uniform records.

Conventions: objHeading 0 left, 1 down, 2 right, 3 up (side view 0 left, 1 right; gyrocopter 0 down, 1 up); playerFacing 0 up, 1 right, 2 down, 3 left; SideExits high nibble right, low nibble left.
