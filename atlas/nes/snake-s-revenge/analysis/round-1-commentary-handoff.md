# Round 1 commentary handoff

Status: complete for the classification of pass-001. Input: phase1-state.json (frozen copy of state.json). ROM classification and maps unchanged.

- Code: all 1,600 code regions read, named and commented (banks 0-7: 95, 506, 58, 152, 198, 38, 223, 330). No unnamed routine, branch or table is left.
- Data: all tables named, formats explained at the tables. About 1,770 members of uniform families are reviewed by format only; review.json says so.
- Source: commentary/source (byte-identical on a fresh verify, see commentary/verification.json); reading copy commentary/reading-after.asm refreshed.
- Method: hand-written overlay in commentary/overlay, placed by build.py; scripts symbolize operands and decode texts but invent no names. Change the overlay, not the generated source. Details in commentary/progress.md.
- review.json is filled; editorial_audit is still pending for the final clean-up.

## For redirect
commentary/uncertainties.md has 13 structural questions. Main ones: 7:FFFE is the interrupt vector; the pointer tables at 7:EFAE, 7:F156 and 7:F202 are split after one byte; 7:F16C and 7:F218 are pointers; 5:8442 is a false split inside an object list; 5:88EC is an empty list.

## Not verified by play
Sounds (named by event, not listened to), looks of most objects, and the few guesses marked in the comments.
