# R1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Scope
Baseline, full static bank-aware walk, all data tables, CHR, gameplay from boot to staff roll. Game: Little Nemo: The Dream Master (Capcom, US 1990, platform game).

## Checkpoint
- maps/pass-002.json = maps/current.json = analysis/state.json, SHA-256 dbe6918f20f678931d477da6defca4680e9991b97fef61cf1150ee5824ee6d4f
- generated/pass-002, analysis/pass-002-verification.json: byte_identical true; map.validate ok
- Input ROM SHA-256 unchanged: 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3
- Superseded: maps/pass-001.json (SHA-256 1ad154a0f11bb92e39d5bb272392603bf45cd130b2e9a5067145777608b4287d)

## Per-bank counts
| 8 KiB bank | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| PRG 0 | 3011 | 4823 | 0 | 358 | 0 | 0 |
| PRG 1 | 3374 | 4755 | 0 | 63 | 0 | 0 |
| PRG 2 | 1120 | 6473 | 505 | 94 | 0 | 0 |
| PRG 3 | 2804 | 5078 | 0 | 310 | 0 | 0 |
| PRG 4 | 2194 | 5502 | 0 | 496 | 0 | 0 |
| PRG 5 | 2191 | 4685 | 0 | 1316 | 0 | 0 |
| PRG 6 | 3351 | 4633 | 0 | 208 | 0 | 0 |
| PRG 7 | 4478 | 3622 | 0 | 92 | 0 | 0 |
| PRG 8 | 3853 | 4079 | 0 | 260 | 0 | 0 |
| PRG 9 | 0 | 4552 | 3640 | 0 | 0 | 0 |
| PRG 10 | 348 | 7844 | 0 | 0 | 0 | 0 |
| PRG 11 | 0 | 8136 | 0 | 56 | 0 | 0 |
| PRG 12 | 2186 | 6006 | 0 | 0 | 0 | 0 |
| PRG 13 | 0 | 8162 | 0 | 30 | 0 | 0 |
| PRG 14 | 7883 | 281 | 28 | 0 | 0 | 0 |
| PRG 15 | 5334 | 2730 | 128 | 0 | 0 | 0 |
| CHR 0 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 2 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 3 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 4 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 5 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 6 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 7 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 8 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 9 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 10 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 11 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 12 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 13 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 14 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 15 | 0 | 0 | 0 | 0 | 8192 | 0 |

## Findings
- MMC3: R6 at $8000, R7 at $A000, banks 14/15 fixed. Four cooperative tasks (scheduler $FC1B).
- Stage data in banks 0-9 at $8000 with object code after it at $A000 addresses; bank 9 text; 10-11 sprites; 12-13 sound; 13 screens.
- 95 object types: spawn $EB9D, update $EC5B, bank $ED19.
- Execution: 11089/18938 opcodes seen in sampled traces, none outside classified code.

## Unresolved (semantic, not classification)
- Selector for CHR banks $12,$13,$18,$19.
- Whether types $0A-$10 are ever dispatched through the bank-7 spawn table (form 7 path would call an address valid only in bank 8).
- 98 bytes embedded in the metasprite area have no parsed user.
- Final staff-roll page not observed; forms 2,7,8 not traced on the ground.

## Deferred
- Meaningful names for most routines (labels are sub_BB_AAAA, Spawn_XX, Update_XX) and behaviour comments: commentary phase.
- Dense tracing of remaining static routines: slow tracing (NES-R1-001) and no classification need.

## Leads
Consumed: none existed. Produced: none.

## Caution
tools/build_map.py --apply regenerates from an empty map and would drop later commentary edits.
