# Investigation ledger

## Method
Recursive descent from reset/NMI/IRQ, the per-mode bank jump tables, PHA/PHA/RTS tables and tile-response tables (scratch/rd.py, gaps.py). Remaining bytes were assigned from their consumers or stream/record formats (scratch/build.py), then compared with runtime instruction starts (exec-coverage.json).

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown). Per-bank table: [progress.md](progress.md).

## Structural findings
- Mapper 4. Banks 0-4 at $8000, 5-D at $A000, E and F fixed. $B1/$B2 shadow the two switchable slots; C3BB maps mode $00 to its $A000 bank.
- Playfields are 62x32 tile maps used both for upload (C45A) and collision (ED0E), with 8-byte masks per tile. Nine ball stores its map at B:AF90-B74F and uploads it by row.
- Sound: 56 stream pointers; streams run contiguously from bank 4 into 5:A33D.
- Seven title keywords at 5:BDDF, described in [gameplay.md](gameplay.md).

## Unreferenced code (Static, reachability unresolved)
- Score registration screen 5:A8C1 (sole caller E:C16D has no caller) and score-tone transmission 5:A85B. Runs when entered artificially (G14).
- Pinball submenu 5:B06F; near-paddle tests 6:A5FE and 7:A4FD; 9:A3F0; E:DE01; E:D4C1; F:F004; F:F0EC.
- D-pad ball movement F:EC25 (ball state $FF).
These labels record "no caller found", not proof of being dead.

## Unresolved
- Selector for CHR banks 0E/0F (L04).
- One trailing byte after the bank 0A mask table, and four Y-angle rows in bank 08 with no reference from their word table; kept inside the adjacent data regions.
- Precise meaning of generically named `table_*` regions.
- Bomber match win for player 1 was not reached (the patch scored for the opponent).

## Scope of claims
Match ends, bonus room, result pages and registration were reached with RAM or PC edits, so they show the code runs, not that the state arises naturally. No full hardware or game compatibility is claimed.

## Round 1 redirect (r1-a)
- Resolved: L04 (CHR 0E/0F in Bomber and Attack), the natural Bomber win, and the false table splits caused by using the wrong $8000 bank or unrelated immediates (L07-L12).
- The "recolour" items hide the flippers. Enemy scripts use twelve directions.
- Still open: natural entry to unreferenced code (L03) and the meaning of a few unread bytes.
- Details: [redirect/r1-a/result.md](redirect/r1-a/result.md).

## Round 2 disassembly
ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

- L07-L13 checked with scratch/r2_verify.py (pointer, stride and terminator closure) and scratch/r2_readers.py (every absolute operand and nearby immediate pair in decoded code), then applied with scratch/r2_apply.py. Do not run scratch/emit.py; it would undo this.
- The $8000 bank decides the false splits: soccer and hockey set bank 1; Bomber, Attack, Thunder, pinball, bonus room and nine ball set bank 0; the score pages set bank 2.
- No reader found for the tails at F:F4FA, F:F50E, F:FA34, E:CCD1 and 5:B228. They are data between identified neighbours; only their use is unknown.
- A 7-set match ends at four sets (G26, patched score).
- Still open: L03.
