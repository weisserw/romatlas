# Handoff: round 1 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: generated/pass-001, maps/pass-001.json (byte-identical). State: analysis/state.json equals maps/current.json.
- Execution coverage: 10354 / 16912 instruction starts (61.2%), sampled and partly RAM-patched.
- Banks 0-9 are data, A-F are code with tables, then 128 KiB CHR.
- Bank roles: 0-5 levels, with object tables in 2 and demo input in 3; 6 metasprites; 7 screens, palettes and object scripts;
  8 spawn lists; 9 sound; A title, maps, item select and game over; B stage effects, warp and item rooms, ending and debug;
  C object scripts; D player; E stage and scroll engine; F kernel, sound driver and main loop.
- State machine: $70/$71 current, $8C/$8D next after fade (0A). Details are in analysis/gameplay.md.
- Reusable tools: scripts/trace.py, t1.py, banks.py, names.py, mkmap.py, check_tables.py, tailscan.py, report.py, natural.py, tour.py, special.py.

Next for commentary: name the 235 Sub_ routines, starting with banks D and E, and comment the state handlers.
Next for redirect: the open questions in analysis/investigation.md. None blocks classification.
No toolkit issues found.
