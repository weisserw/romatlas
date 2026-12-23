# Handoff: round 3 commentary

**Input:** pass-003. **Output:** commentary/source on a pass-003 baseline, editorial audit renewed. No map change.

ROM classification: 131088 / 131088 bytes, of which 131086 by evidence and 2 by a user-authorized fallback. The fallback is not proof.

**Done**
- Round 2 commentary copied whole to analysis/round-2/commentary; hashes in analysis/round-2/commentary-files.sha256.
- Fresh baseline prepared from pass-003; source rebuilt from the carried notes.
- `LoneRts5` is now `UnreferencedByteBank5`, `LoneRts7` is now `UnreferencedByteFixedBank`. The comments say: one byte, meaning unknown, data only by fallback, RTS likeliest, nothing known to reach it.
- 299 routines read again (96 random, 203 chosen for timing and ObjDrop comments). 21 places changed, 11 of them wrong statements; most were durations one frame short. Details: commentary/editorial-audit.md.

**Checks**
- `render.py gaps`: nothing unnamed or uncommented. The two RAM addresses it lists are written as VramQueue-5 and VramQueue-1.
- Review: 1283 / 1283 entries, 1412 units, 22 of them changed and read again.
- Toolkit `verify`, `read` and `audit` pass, byte_identical true.
- Archive recipe, tried in a scratch directory only: it reproduces the source exactly.
- ROM, maps, generated files and analysis/state.json are unchanged by hash.

**Open.** No remaining ranges and no ready leads. A few wrong details may remain in routines not read again. No new toolkit issues. Current terminal handoff: [terminal-round-3.md](terminal-round-3.md).
