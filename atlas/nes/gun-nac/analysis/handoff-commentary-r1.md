# Handoff: commentary round 1

Status: complete for all 2181 classified regions. Not interrupted, no ranges remain.

Verification: `commentary.py verify` reports byte_identical true; reading-after.asm
refreshed afterwards. game.asm sha256 66f53052...0cc8
(7b0d27f8...29bb before the follow-up). `audit` was not run and
`editorial_audit` is pending, as reserved for final acceptance.

## Counts
Measured by regex over label definitions and instruction operands after `.segment "IMAGE"`:
- address-derived labels: 1434 before, 0 now; the toolkit's naming check finds none
- bare numeric memory operands: 15610 before, 0 now
- 4225 labels, about 1940 of them local `@` labels

## Follow-up after the first review
Scripts are in commentary/tools. A run ends at any comment line except the generated region header.
- Runs of 60+ instructions without a comment (runs.py): 99 before (8329 instructions), 0 now.
  Runs of 30-59 (runs.py 30 59): 208 (8994) before, 184 (6710) now. The rest were left as linear code;
  those of 30-37 were reread only where they do arithmetic.
- Address immediates (ptrscan.py, then read by hand): 13 split pairs were numeric, none known now.
  Remaining scanner hits are coincidences. $AC/$53 in Reset are the boot signature and got names;
  $83/$01 in TitleLogoColorAnim are DrawCols and Y, not a pointer.
- Flag immediates (flagcount.py): 557 of 707 named, before only the button bits. Of the other 150,
  144 are sprite palettes, 5 star speeds, 1 an upload flag at 0:$889E.
- Corrected while rereading: ChooseHoverTarget distance (40 to 48 pixels), master fade direction,
  steering times of 4:$A918 (ten seconds) and 6:$B9BC (five), map row halves at F:$F043 (left and right).

## How it was written
- All code was read; routine names, branch names and comments were written by hand in commentary/notes.
- Scripts applied them, joined parent and branch name for 86 branches reached from another
  routine, numbered repeated local names, and gave stage data ordinal names.
- review.json: 1629 region and unit summaries are the hand-written comments; 1117 for data and
  137 for code are short lines generated from the reading code or the parent routine.
- Stage data streams were parsed by format and not described one by one.
- Character banks were described from tile sheets.

## Questions for redirect
1. Boundary: ScoreValueTable starts at E:$DCD0; ObjectScoreClass has 208 entries. The map is one byte off.
2. Wrong bank context in phase 1. Correct targets: F:E125, E15D, E1B0, E1B3, E1E3, E261 use bank 2;
   F:E1A2, E1A5, E1A8, E246, E249, E24F use bank 0; F:ED5E and F009 use bank 11, so 0:$8009 is no
   separate entry; 0:800C-802F reads bank 8.
3. 2:$866D reads $A325,y. The table is in bank 3, but for object types below $30 another bank may be
   mapped. Worth one bounded run.
4. FloorTurretHealth (7:$ADED) has four values but is indexed by rank up to 7.
5. Routines without a known caller: E:C311, C4FD, C560, C5A9, C64B, CC92, D6C1, D847, 2:8683,
   0:869F, 4:B6BC, F:E934, F:E93F, B:895D, B:8E55. Tables without readers: 5:AD3A, 5:ADCC, 6:BCCF.
   L-002 in part: 3:A40D is reached. The stage-clear code at F:E33B stores it as the player's state address.
6. Sounds $0E, $2D, $3A and $41 have no known request.
7. L-001: every object type now has a name describing its behaviour. None was matched to a picture
   or a running game. L-004 was resolved from code: Select and Left on the first shop visit give
   10 units once.
8. SplittingShell in bank 7 reads an opcode byte with `lda Random` instead of calling it, so its heading
   is constant. Probable bug of the game, not run.

Open meanings are listed in commentary/uncertainties.md.
