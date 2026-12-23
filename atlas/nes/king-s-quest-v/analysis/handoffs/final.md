# Final handoff

Terminal state: whole-ROM classification complete on pass-004.
ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Game: King's Quest V: Absence Makes the Heart Go Yonder! (NES, MMC3).
- Map: `maps/current.json` = `maps/pass-004.json`. State: `analysis/state.json`. Both validate.
- Commentary: final audit passed; 1449/1449 regions and 2607/2607 units reviewed; rebuild byte-identical.
- Classification is structural. Execution coverage is separate: 7501 of 9853 6502 instructions, partly from edited emulator state. The duel, ending and credits were reached only through edited room or event state.
- No unknown bytes, so no rejection review applies. No ready leads.
- A third redirect pass was not run. Round 3 changed evidence text and provenance only, and its three new questions (N1-N3 in `commentary/uncertainties.md`) are about behaviour read from code, not structure.
- Still open: small data regions with unknown role, 19 routines without a known caller, and field meanings S2-S6, S9 and S12. See `commentary/uncertainties.md`.
- Not proofread or viewed: message texts as a whole, tile maps, sprite frames, CHR tiles, note streams and samples.
- US release year 1992 rests on Wikipedia (region not stated) and PriceCharting; no primary source was found.
- Archive inputs: `archive-options.json`, checked without archiving by `analysis/tools/check_archive_ready.py docs` and `recipe`.
