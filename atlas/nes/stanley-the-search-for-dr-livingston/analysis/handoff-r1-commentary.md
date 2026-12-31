# Handoff: round 1 commentary

Status: COMPLETE for the classified source. The 4 unknown bytes stay unknown. The final editorial audit was not run and is still pending.

## Scope and coverage
All 2102 review regions are marked reviewed, each with a `basis` field that says how it was looked at.

| Bank | Regions | Code regions | Named routines and entry points |
|---|---|---|---|
| Header | 1 | 0 | 0 |
| PRG 0, 1, 2 | 227, 41, 42 | 0 | 0 |
| PRG 3 | 101 | 12 | 12 |
| PRG 4 | 242 | 0 | 0 |
| PRG 5 | 150 | 1 | 1 |
| PRG 6, 7, 8, 9 | 21, 27, 46, 19 | 0 | 0 |
| PRG A | 242 | 11 | 12 |
| PRG B | 181 | 38 | 39 |
| PRG C | 155 | 44 | 46 |
| PRG D | 186 | 75 | 79 |
| PRG E | 158 | 126 | 135 |
| PRG F | 135 | 96 | 122 |
| CHR | 128 | 0 | 0 |

Every branch target, RAM cell and data reference has a name. No name contains an address.

## How it was done
- Notes were written by hand per routine while reading a listing. `commentary/tools/gen.py` puts them into `commentary/source`.
- Names and headers of indexed families (metasprites, rooms, enemy scripts, spawn lists, dialogs, songs) come from rules in `names.py`, driven by the owner tables.
- `review.json` was filled by a script. For code and tables its summary is the comment written there. For metasprites, dialogs, messages and sound streams it is decoded from the data (593 frames, 47 dialog scripts, 125 texts, about 100 streams). These summaries state facts such as size or note count, not interpretation.

## What was read
- Code: all 403 regions, as listings.
- Tables: values compared with comments and consumers.
- Texts: read in full. Sound: read as decoded notes, not heard.
- Metasprites, all 151 room screens, slides and all CHR pages: looked at as rendered sheets. Metatile, terrain and property bytes were not checked one by one.

## Verification
- `commentary.py verify`: ok, byte_identical true. `commentary.py read`: refreshed.
- `scan.py`: no address-like names, no bare numeric operands. Two one-line shared returns have no header.
- Accuracy check: 60 of 476 comments with numbers were drawn at random and compared with the code. One was imprecise (16 rows fetched, not 15). Reading all tables again found wrong comments on projectile_velocity and area_start_positions, wrong labels in slide_screen_pointers and projectile_set_pointers, and a wrong unit in the room headers. All are fixed. Similar small errors may remain in comments outside the sample.

## Representative locations (commentary/source/game.asm)
Search for the label: ApplyCheckpoint, ValidatePassword, RunDialogScript, OpenDialogBox, SpawnPlatforms, ProjectileCollisions, ScanSpawnColumns, AnimateEnemy, EnemyTerrainCollision, SpawnPickups, LoadRoom, ApplyTerrainProbes, ProbeTerrain.

## Unresolved and gaps
- Unknown: A:8B29-8B2A, B:B3EA, E:DAD0. No new evidence.
- Meanings inferred from pictures, possible slips in the original, and material without a reader: `commentary/uncertainties.md`.
- Comments describe code reading. This phase ran no new gameplay to confirm them.
- UploadColumn is unrolled and has only a few comments; metatile and screen data are not explained tile by tile.

## Leads
L-004 is answered. L-006 to L-013 are new in `analysis/leads.json`. The best ones to run first: L-006 (mapCell after a continue), L-010 (captor in slot 0), L-007 (platform over an enemy).

## Caution
- Edit `commentary/notes`, not `game.asm`; the generator overwrites it.
- `review.py` marks everything reviewed again. Read changed code before running it.
