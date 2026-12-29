# Handoff: round 1 disassembly

- Scope: one disassembly pass. Commentary and redirect not started.
- Checkpoint: round-1-disassembly. Verification: byte-identical, [report](round-1-disassembly-verification.json).
- ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).
- Findings and unreferenced code: [investigation.md](investigation.md). Modes, controls, keywords: [gameplay.md](gameplay.md).
- Routes and patches: [scenarios.json](scenarios.json). Leads: [leads.json](leads.json). Toolkit: [toolkit-issues.md](toolkit-issues.md).
- Unresolved: natural reachability of unreferenced routines (L03); CHR 0E/0F selector (L04); meaning of generic `table_*` data.
- Deferred: multiplayer, WATCH and 5/7-set variants (G17); most `sub_BB_ADDR` names, which commentary should replace.
- Regenerate the map with scratch/emit.py. It rewrites state.json from scratch/build.py, so do not run it after manual map edits.
