# Commentary progress

Commentary is complete for the whole image (header, PRG banks 0 to 15, CHR). Baseline: frozen map pass-003.
The final editorial audit is done: `editorial-audit.md`. No range remains open.

## How the source is maintained

`source/game.asm` is rendered. Do not edit it directly: the next build overwrites it.

- `notes/0.txt` to `F.txt`: names, explanations, branch names, operand symbols, one file per 8 KiB PRG bank. Format: header of `tools/notes.py`.
- `notes/ram.txt`, `alias.txt`, `const.txt`, `enum.txt`, `chr.txt`, `banks.txt`: RAM, reused RAM, constants, value names, CHR pages, bank titles.
- `python3 commentary/tools/build.py [A -raw <bank|all>]` renders the source and lists anything unnamed or numeric.
- `python3 commentary/tools/review.py` copies the explanations and current line numbers into `review.json`. Run it after every build,
  because line numbers move. It skips regions without a note and never touches `editorial_audit`.
- `python3 commentary/tools/show.py BANK LO HI` prints a compact reading view. `edit.py` and `setl.py` change notes safely.
- Then run `commentary.py verify` and `commentary.py read`.

Addresses appear only in the notes files, as keys. They are not part of any symbol.

## Conventions

- Side A is players 0 to 10, side B 11 to 21; Team1 and Team2 are the countries, independent of the side.
- RAM reused by several scenes has one general name and scoped names (`v` lines) valid only in the routines that use it.
- Branch labels are local (`@Name`). Those reached from another routine or a table become `Routine_Name`.
- `-` entries are continuations of a block that the map splits; they carry text but no symbol.
- `FAR_x` and `BANK_x` are far-call numbers; pointer halves are written `<Label` and `>Label`.

## Round 2 scope

- The notes of round 1 were carried over by physical range to a fresh baseline of pass-003. The round 1 tree is kept in `analysis/round-1/commentary`.
- New notes were written for the changed ranges: four data regions in bank 2, two code fragments (09:ABE4, 0A:916A) and the two tables before them.
- R1-L07 was applied, item by item, after checking the code.
- All code that round 1 had read only once was read a second time against its name, header, branch names, operands, constants and tables.

## Second reading by bank

"Round 1" counts instructions in the 161 stretches listed in `notes/read-twice-r1.txt`; "round 2" counts the rest, as shown by `tools/reread.py`.
"Errors" counts corrected wrong statements or names; it was made from the list of edits and is approximate where one slip affected several places.

| Bank | Instructions | Second reading in round 1 | In round 2 | Errors | What was wrong |
|---|---|---|---|---|---|
| 0 | 960 | 180 | 780 | 8 | foul-scene fade, computer's coin choice, red card value, replacement of dismissed players |
| 1, 3 | 0 | - | - | 0 | data only |
| 2 | 0 | - | - | 3 | names and extents of the overview maps |
| 4 | 1155 | 279 | 876 | 8 | volume and duty events swapped, caption timing, envelope and fade meaning |
| 5 | 2315 | 1253 | 1062 | 13 | corner arrows swapped, confetti push inverted, password bit order, cup match lookup labels |
| 6 | 1281 | 301 | 980 | 14 | formation names rotated, RunAtGoal was running out of the own end, aim buttons, pass angles |
| 7 | 558 | 64 | 494 | 3 | who starts the second half, unreachable jumps |
| 8 | 123 | 123 | 0 | 0 | descriptors checked by script against their names |
| 9 | 2145 | 1371 | 774 | 5 | toggle buttons, shoot-out tests, cards of substitutes |
| A | 3624 | 1295 | 2329 | 17 | throw-in was called clearance kick, goal-line labels swapped, kickoff taker, FaceBall |
| B | 3011 | 1012 | 1999 | 12 | automatic run, defenders' chase, chase band limits, header/overhead choice, parry, throw-in buttons, kickoff direction |
| C | 2390 | 1279 | 1111 | 2 | flags move past each other, misplaced note |
| D | 1691 | 697 | 994 | 2 | trophy fade is a ceiling, goalkeeper's reaction time |
| E | 1423 | 984 | 439 | 3 | square root result, empty camera hooks, sound-test columns |
| F | 3324 | 1386 | 1938 | 15 | pause panel states, tile offset is XORed, record byte order, random generator, camera limit, warm start, pitch axis |

The RAM list had further errors: ReflectAlong and ReflectAcross were swapped, BallAlong had the wrong sign and PauseState the wrong meanings.

## Measured state

- `review.json`: 3,222 of 3,222 regions reviewed, 2,258 units, none pending; editorial audit reviewed.
- 2,151 global labels and 1,785 local branch labels. No mechanical or address-derived label remains, and no numeric memory operand.
- The one pointer shown as a number is the zero entry in FarEntries_SoundSprite (bank 4), explained there.
- `commentary.py verify`: ok, byte-identical. Reading copy refreshed from the same source (41,800 lines).

Restorable copies: `generated/source-good/` (last good source) and `generated/notes-good/` (its notes).

## Depth of review

- The code has 24,000 instructions. 10,224 had their second reading in round 1 and 13,776 in round 2, so all were read at least twice.
- Two readings do not prove the absence of errors. The stretches read twice in round 1 also contained some, found in round 2 when related code led
  there: the goal-end labels in CheckGoalFromOutside and KeepBallInNet, the pitch-axis note and the slow-ball rule in CheckKeeperContact.
  The final pass read those stretches a third time and found 18 more errors. The 13,776 instructions of round 2 have had no third reading.
- Pointer, parameter and text tables were read as data. For bulk content (pitch and overview maps, screen layouts, music streams, metasprite bodies)
  the structure and the consumer were checked, not every byte. CHR pages were classified by eye plus the bank numbers used by the code.
- Scripts were used to carry notes over, render, list ranges and compare tables with their names. They do not count as reading.

## Tools added in round 2

`reread.py BANK [LO HI] [-all]` (second-reading view; hides stretches read twice in round 1 unless `-all`), `fix.py FILE` (exact replacements in a notes file).
From round 1: `show.py`, `stretches.py`, `view.py`, `addnote.py`, `setl.py`, `edit.py`.

## Final pass

- R2-L04 applied, 11 of 11 rows.
- Third reading of the 161 stretches in `notes/read-twice-r1.txt` (10,224 instructions).
- Renamed: the offside scene (DrawOffsideScene, OffsideFrame, Sprite_OffsideFrame*), the thrown objects (DrawThrownObjects, Sprite_ThrownObjects*),
  CelebrationPhase1_PanUp, StreamLowerHalfAttributes, SONG_MATCH, and a few branch labels.
- Details, limits and results: `editorial-audit.md`.
