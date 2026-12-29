# Commentary round 1: progress

Status: complete for the current classification. Unread code: none.

- Code regions read, named and commented, banks 0-7: 95, 506, 58, 152, 198, 38, 223, 330 (1,600 of 1,600). Every branch label is named.
- Data: every table has a name and a note; members of uniform families are named from their table, with the format explained at the table.
- review.json: all 4,247 regions have a summary and source lines; family members are marked as reviewed by format only. editorial_audit is untouched (pending).

How it is built: names and comments are written by hand in commentary/overlay (bankN.txt, notes.txt, symbols.txt, enums.txt, scoped.txt, families.py). `python3 commentary/overlay/build.py build` writes commentary/source, `review.py` also fills review.json, `build.py gaps -q` lists missing names, `build.py dump BANK START END` prints a compact listing. Edit the overlay, not commentary/source, or the next build overwrites the change.

Conventions worth knowing: objHeading 0 left, 1 down, 2 right, 3 up (side view 0 left, 1 right); playerPose $FF crouching, 0 standing, 1 lying; SideExits high nibble right, low nibble left.
