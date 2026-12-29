# Round 1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: baseline. Output: checkpoint pass-001 (maps/pass-001.json, generated/pass-001), verified byte-identical. Current map: maps/current.json.
- Rebuild: `python3 analysis/tools/classify.py -v`, then `python3 analysis/tools/savemap.py`. Do not edit state.json regions by hand and then run classify.py: it replaces them all, including commentary. After commentary starts, edit the map through the toolkit only.
- Names: 141 code routines have working names; the rest are Sub_/Loc_ with callers in the evidence. Data names state the format or reader. Decoded text is in the comments of text regions.
- Lookup: `m6502.py BANK CPUHEX N` disassembles, `xref.py ADDRHEX [w] [-c]` finds users.

## Where to start
- Main loop: NMI $C093 -> $C45C (mode $18) -> $D27C (gameplay state $34).
- Objects: $CE76/$CE9C (type $0533,X, state $0543,X).
- Sound: bank 0 $8003/$8017/$81AC, directory $8BB0.
- Rooms: $EE73/$EED2, objects $CC2F. Ending 3:$BB87, password 3:$B3F8, menus and radio 4:$A2E4.

## RAM
$18/$19 mode/substate, $1B frame, $23 main bank, $27/$28 CHR banks, $34 gameplay state, $35 pause, $36 freeze, $3A/$3B timer, $40 view (0 top, 2 side), $41 message, $4A player state, $54/$55 area/room, $5B alert flags, $6F rank, $70 life, $9C phase, $F5/$F7 pad pressed/held, $06C0 pistol ammo.

Uncertainty and open questions: analysis/investigation.md. Scenes: analysis/scenarios.json. Toolkit: analysis/toolkit-issues.md.
