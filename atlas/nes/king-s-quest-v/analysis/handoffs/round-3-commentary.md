# Round 3 commentary handoff

- Status: complete on pass-004; map and state unchanged. Final audit passed (`commentary/audit.json`).
- 1449/1449 regions and 2607/2607 units reviewed, none pending. Rebuild byte-identical (`commentary/verification.json`). Reading copy: `commentary/reading-after.asm`.
- Round-2 commentary is intact in `analysis/round-2/commentary`.
- All corrections of the round-2 redirect are applied; S1, S7, S8, S10, S11 and both suspected bugs are closed.
- Read against the code: all 399 single-room handlers and tasks, all 352 room scripts, the 6502 code of banks 0 and 28-31. Not read or viewed: message texts as a whole, tile maps, sprite frames, note streams, CHR, samples. Details: `commentary/editorial-audit.md`.
- Main correction: the bytecode carry flag after a comparison means "less than". Generated "at least" conditions of round 2 were reversed.
- For redirect (read from code, not run; `commentary/uncertainties.md`): N1 SearchFromBottom stop address, N2 articulation 20 never dispatched, N3 StopSfx keeps the channel from the music. None affects the map.
- Numbered names left: 177 room handlers, 7 actors, and sets, packs, songs, effects and patterns.
- To edit: change `commentary/notes/` or `tools/render.py`, then `tools/build.py --write`, `tools/review.py` and `commentary.py verify`, `read`, `audit`.
- Toolkit: no new issue.
