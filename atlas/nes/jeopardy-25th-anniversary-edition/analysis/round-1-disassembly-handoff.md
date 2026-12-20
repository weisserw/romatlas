# Round 1 disassembly handoff

- Scope: structural classification of the whole ROM (Jeopardy! 25th Anniversary Edition, NES, US, 1990).
- Checkpoint: `pass-001` (`maps/pass-001.json`, `generated/pass-001`). Map validates; rebuild is byte-identical.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Text | Image | Padding | Unknown | Instructions: static / fetched naturally / fetched incl. patched RAM |
|---|---:|---:|---:|---:|---:|---:|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 | - |
| 0 | 12672 | 4078 | 2843 | 12928 | 247 | 0 | 5964 / 1555 / 2348 |
| 1 | 2040 | 1400 | 22142 | 6929 | 257 | 0 | 970 / 442 / 593 |
| 2 | 507 | 441 | 31521 | 0 | 299 | 0 | 249 / 0 / 0 |
| 3 | 1944 | 2656 | 27859 | 0 | 309 | 0 | 890 / 390 / 400 |

## Findings
- Code is mostly in bank 0. Banks 1-3 hold compressed clue topics; bank 1 also has board and text routines, bank 3 the sound driver.
- Far calls: `LDX #lo / LDA #bank / LDY #return bank / JSR $FF80`. Frame handlers are pointers in $05/$06, run from NMI.
- Labels and roles come from `analysis/tools/names.py` and `data.py`. 227 of the 306 code regions have a label but no role text yet.
- Played through to the winner screen and automatic restart; the later stages needed RAM patches ([scenarios.json](scenarios.json)).

## Unresolved and deferred
- Questions Q1-Q5 in [investigation.md](investigation.md); ready leads L1-L5 in [leads.json](leads.json). None blocks classification.
- Commentary: missing routine roles, branch and RAM names, and multi-record text regions that could be split per message.
- Snapshots for continuing play: `analysis/snapshots/` (menu, right, wrong, r2cpu, fin1). `play.py` finds them by name.
- `build_map.py --rebuild` overwrites later map edits; use `map.annotate` from here on.
- Toolkit: [toolkit-issues.md](toolkit-issues.md), one confirmed bug and one missing feature, no blockers.
