# Handoff: round 1, disassembly

Scope: one full disassembly pass over all PRG and CHR, plus bounded gameplay.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). Rounded, not complete.

Checkpoint: maps/pass-001-final.json, byte_identical true, map.validate ok. analysis/state.json and maps/current.json match it. maps/pass-001.json is an earlier, slightly less refined checkpoint of the same pass.

| Area | Code | Data | Text | Padding | Unknown |
|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 |
| bank 0 | 1681 | 12608 | 0 | 2095 | 0 |
| bank 1 | 0 | 14520 | 0 | 1864 | 0 |
| bank 2 | 1366 | 4289 | 420 | 10309 | 0 |
| bank 3 | 0 | 12233 | 0 | 4151 | 0 |
| bank 4 | 3120 | 7504 | 0 | 5760 | 0 |
| bank 5 | 4195 | 6799 | 0 | 5390 | 0 |
| bank 6 | 4288 | 9227 | 0 | 2869 | 0 |
| bank 7 | 10374 | 2548 | 0 | 3461 | 1 |
| CHR | 0 | 131072 (image) | 0 | 0 | 0 |

Unknown range: bank 7 CPU $C2D5 (file 0x1C2E5), 1 byte.

## Findings

- MMC1, 8 x 16K PRG switched at $8000, bank 7 fixed. NMI $EBFE, RESET $EB00, IRQ $F5FE.
- Far calls: $C0D1 -> $F639, A = bank<<4 | index, table at $8000. All ids are immediates.
- Inline jump tables follow JSR $F61C and $FDE9; RLE nametables follow JSR $F490/$F44D, which return to the caller's caller.
- Bank 1 is 60 room views of 240 bytes. Bank 3 holds 34 sounds and parses without conflict. 6:$8072 is 15 floor maps of 196 bytes. 13 RLE screens each decode to 1024 bytes.
- 15 code blocks (599 bytes) have no caller, including an unused selection screen at $D4FF.
- Report choice at 2:$839A: nothing lost = TOTAL VICTORY, rescuer lost = DIFFICULT MISSION, otherwise DISASTER.

## Gameplay

- Unpatched: intro, menu, map, street, three snipers shot, GAME OVER.
- RAM-patched: scope, command map, rappel, Training interior, GAME CLEAR, TIME OVER, the three reports, Jupiter up to rappel.
- Not reached: natural sniper success, natural window entry, Jupiter interior, other floors, hostage pickup, confirmed kill.

## Unresolved and deferred

- Weak-format data and callerless code: analysis/investigation.md INV-02 to INV-06.
- LEAD-01 and LEAD-02 (natural transitions, Jupiter interior) are ready. Deferred because they add gameplay evidence, not bytes.
- Fetch coverage is limited to short windows because tracing is about ten times slower (NES-TRACE-01).

## Files worth keeping

- tools/names.json, seeds.json, annotate.py, apply.py: rebuild the map from maps/baseline.json. tools/counts.py: per-bank counts and observed-PC check.
- tools/walk.py, hidden.py, tables.py, music.py, xref.py, dis6502.py: static analysis.
- tools/play.py and tools/routes/: numbered input routes. Run from the workspace root in order; they write snapshots to scratch/.
- scratch/*.snap (same-build snapshots, about 75 MB) are used by the routes and trace_windows scripts and can be regenerated. scratch/regs.json is generated.
