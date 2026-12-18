# Round 1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Scope: one full disassembly pass over Golgo 13: Top Secret Episode (US NES, MMC1, 128 KiB PRG, 128 KiB CHR), from raw baseline.
- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001). analysis/state.json and maps/current.json hold the same map.
- Verification: `python3 run.py checkpoint pass-001` returned ok true and byte_identical true (analysis/pass-001-verification.json, map SHA-256 7a37dcca...029f3a). Input SHA-256 unchanged.

## Counts
| Bank | Code | Data | Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 16 | 0 |
| PRG 0 | 9 | 16294 | 0 | 81 | 0 | 16384 | 0 |
| PRG 1 | 6915 | 8265 | 931 | 273 | 0 | 16384 | 0 |
| PRG 2 | 2139 | 14226 | 0 | 19 | 0 | 16384 | 0 |
| PRG 3 | 3706 | 2806 | 9826 | 46 | 0 | 16384 | 0 |
| PRG 4 | 8037 | 8001 | 236 | 110 | 0 | 16384 | 0 |
| PRG 5 | 5380 | 10240 | 0 | 764 | 0 | 16384 | 0 |
| PRG 6 | 6204 | 9367 | 0 | 813 | 0 | 16384 | 0 |
| PRG 7 | 11151 | 4891 | 16 | 326 | 0 | 16384 | 0 |
| CHR (32 x 4 KiB) | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 |
| Total | 43541 | 74106 | 11009 | 2432 | 131072 | 262160 | 0 |

Exact unknown ranges: none.

## Findings
- Bank roles: 0 scene layouts; 1 pause screen, text crawl/staff roll and first-person objects; 2 first-person engine, metatiles and palettes; 3 dialogue and captions; 4 mazes; 5 intro, sniper scenes, ending and sound driver; 6 side-view objects; 7 fixed engine.
- Banks 0-6 sit at $8000 and bank 7 at $C000. Code views use 8 KiB indices [2b, 2b+1, 14, 15]. Each low bank starts with a reset stub viewed at $C000.
- Jump tables and uncalled entries are listed with reasons in analysis/tools/tables.py. Transition codes and RAM addresses are in analysis/gameplay.md.
- To rebuild the map: tools/flow.py, tools/buildmap.py, tools/savemap.py. They need analysis/scratch/cdl.pkl; copy it from analysis/evidence/helper-cdl-r01.pkl.

## Gameplay
Reached: intro, title, level select, all 79 side-view scenes, pause, first-person scenes $50-$69, mazes $78-$89, sniper scenes, final boss, ending text, cast, staff roll, END, continue screen. Late stages used RAM patches. The final boss, the first-person clears, the first sniper hit and END were seen in the helper interpreter only. Recipes are in analysis/scenarios.json.
Not reached: an unpatched playthrough, a maze solved by normal play, the continue-limit reset.

## Unresolved
- 239 `*_table_*` data regions (21,821 bytes) have known consumers but no full record layout; 25 of them (968 bytes) were never read in play, so their roles rest on operand references and neighbours.
- Most routine labels are still `sub_bN_XXXX`. Commentary should name them.
- Uncalled routines and disabled captions: L-001, L-002, L-003, L-005.
- Random play sometimes jams at RAM $0524 in the helper interpreter: L-006.

## Deferred
- Unpatched full playthrough: no expected classification gain.
- Continue limit (L-007): static reading is clear.
- Broad toolkit tracing: about 1-2 traced frames/s (TK-001).

Toolkit findings: TK-001 missing feature, TK-002 minor documentation mismatch; no blockers. See analysis/toolkit-issues.md.
