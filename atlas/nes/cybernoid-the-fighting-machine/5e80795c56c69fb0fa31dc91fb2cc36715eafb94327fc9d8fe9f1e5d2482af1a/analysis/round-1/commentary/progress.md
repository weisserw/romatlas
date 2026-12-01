# Commentary progress

## Round 1 (pass-001 baseline) - COMPLETE for current-source readability

Scope: all classified source, physical $0000-$FFFF of the iNES file: header, PRG $8000-$FFFF
(code $8000-$BE1F and $ECC3-$FFB2, all data/padding/vector regions, the 3 unknown ranges with
boundary notes) and the four CHR banks (image only).

Method: commentary/source/game.asm is generated from the frozen before/game.asm by
analysis/scripts/round-01-commentary/asmtool.py using the spec*.py tables (RAM/constant symbols,
routine labels with header comments, branch labels, inline notes, data labels and region notes).
Instruction bytes and .incbin ranges are unchanged; data labels are placed with .org/.reloc.
Unnamed branch targets get descriptive names from the target's first action (checkX, setX,
return, toX, loopX ...); about 110 generic @skip/@loop/@next labels remain on minor branches.
If source/ is edited by hand later, do not re-run the generator over it.

Result: 205 named routine/entry labels with header comments, 300 RAM symbols, 130 data labels,
region notes for all large data blocks. review.json: 499 scaffold entries reviewed with
594 units; editorial_audit left pending (final acceptance only).

Key interpretations: room drawing format (DrawRoomStep), room object headers (InitRoom),
NMI VRAM-readback collision system (ship neighbour tiles, shot/bouncer/bomb/enemy probes),
player shots as background tiles, special weapons (Bombs, Genocide, Shield, Bouncers, Seekers;
TESTMODE panel), enemy bullets with Bresenham stepping, formations, hazards, bonus objects
($0539 dispatch), score/cargo/time digits, CNROM mid-frame CHR splits on the front end, music
driver format.

Verification: commentary.py verify -> byte_identical true (see handoff for the final run).
Deferred: none for readability. Open leads: L001-L003 (existing), L005-L007 (new).
