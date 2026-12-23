# Round 1 disassembly handoff

**Scope:** one disassembly pass from a fresh workspace. LIFE FORCE (Konami, NES, US 1988), mapper 2.

**Checkpoint:** pass-001 (maps/pass-001.json, generated/pass-001). Validated; rebuild byte-identical.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
Rounded: two bytes are still unknown, so the ROM is incomplete.

**Findings**
- Code is mostly in banks 5 and 6 (objects) and 7 (fixed engine). Banks 0-4 are mostly graphics, maps, metasprites and sound; bank 3 also holds the sound driver.
- Object handlers are reached through 7:D595 (type) and per-type state lists. The per-stage bank tables are 7:E681, E692, E6A3 and E6B4.
- Formats and bounds: analysis/investigation.md. RAM map and stage shortcuts: analysis/gameplay.md. Routes: analysis/scenarios.json.
- All six stages, five of the bosses, the ending, game over and continue were seen, mostly through RAM patches.

**Unresolved**
- R1-L1 5:8220 and R1-L2 7:EF6D: lone $60 bytes with no references (analysis/leads.json).
- Whether the unreferenced alternate entries listed in progress.md are ever used.

**Deferred to commentary**
- Names for object types, handlers and most tables (50 labels so far).
- Several "table" regions hold more than one table; split them where that helps reading: 7:D333, 7:D8EE, 7:DBC5, 7:E8D9, 7:F557, 6:896B, 6:8E34, 6:9294, 4:B579, 5:9519, 5:ADE4.

**Toolkit:** NES emulator.input needs `buttons:[...]`; the button/pressed form is silently ignored. Tracing is about 10x slower than untraced stepping. See analysis/toolkit-issues.md.
