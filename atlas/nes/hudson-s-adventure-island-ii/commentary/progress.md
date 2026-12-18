# Commentary progress

Complete for all classified source of map generated/pass-003. Remaining ranges: none.

| Banks | State |
|---|---|
| header, 0-9 | formats described, records rendered, tables named |
| A, B, C, D, E, F | every routine, table and branch label named; every routine commented and reread |
| CHR | 32 pages named by number, binary |

How to change the source: edit commentary/tools/notes/*.txt, then run
`python3 commentary/tools/build.py -e 20` and `python3 commentary/tools/review.py`, then verify, read and audit.
build.py overwrites source/game.asm, so do not edit that file by hand without moving the change into the notes.

| Tool or file | Use |
|---|---|
| notes/objects.txt | object ids: name, confidence, description |
| notes/const.txt, consthelp.py | other constants |
| notes/ram.txt, families.txt, 0.txt-F.txt | RAM, table families, banks |
| read.py BANK [FROM TO] | compact print of routines for rereading |
| edit.py FILE | exact-text edits of notes |
| build.py -u BANK | lists missing names |

History: the versions made from generated/pass-001 and generated/pass-002 are kept in analysis/round-1/commentary and analysis/round-2/commentary.
Names and comments were carried over by physical range.

Round 3 (correction pass): prepared again from pass-003, which differs from pass-002 only in labels and evidence. D01-D18 of lead L12 and six
further small faults are corrected, with the names of analysis/handoff-r3-disassembly.md. Instructions and data are unchanged.
Object 6B is OBJ_LAVA_BALL_LONG_PAUSE here; scripts_fmt.py renames its two map labels, which still say LavaBallSlow.
Closing check: 18 random code units outside the r2-review sample. Three comments corrected; 42 spare jump entries are now numbered by build.py
(SpareEntry1 and so on), because the map labels end in the low byte of the address.

Final editorial pass: the map is unchanged since pass-003, so this commentary was continued, not prepared again. E01-E04 of lead L15 are applied
in notes F.txt, D.txt and C.txt; compared with the source before, only these four comments differ.

Optional later work: song names, a second reader for the routines outside the r2-review and r3-acceptance samples.
review.py copies editorial-audit.md into review.json, so run it again after an edit of that file.
