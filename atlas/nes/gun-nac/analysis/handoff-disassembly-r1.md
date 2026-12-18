# Handoff: disassembly round 1

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Game: Gun-Nac (US), MMC3, 128K PRG + 128K CHR. Checkpoint pass-001, byte_identical true.
- State to load: analysis/state.json. Portable map: maps/current.json.
- Unknown bytes: 0 in every bank. Stopping point reached; not interrupted.

## Context rules
- prg_banks = [8000, A000, 14, 15]. Bytes after JSR $E649 and JSR $E699 are 4 inline operands.
- Banks 0/1 engine, menus and story; 2 object dispatch; 3-7 object code; 8-A stage data; B sound driver; C/D music; E/F fixed.

## For commentary
- About 230 routines are named; the rest are Sub_, Code_, ObjState_ or ObjNN labels. Tables Tbl_* name only the consumer.
- RAM map and controls: gameplay.md.
- Play recipes and snapshots: scenarios.json; run scripts in scratch/ from that directory.
  Re-create regions with scratch/build.py; scratch/final.py overwrites state.json, so do not run it after editing the state.

## Weak points and leads
- See "Limits" and "Code with no known caller" in investigation.md, and leads.json (L-001 to L-005).
- Toolkit: send NES input as a `buttons` list (TK-001); sample traces because tracing is slow (TK-002).
