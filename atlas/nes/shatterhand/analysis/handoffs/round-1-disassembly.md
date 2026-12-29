# Round 1 disassembly handoff

Scope: initial disassembly pass of Shatterhand (NES, US, December 1991, Jaleco/Natsume; MMC3, 128K PRG + 128K CHR).
Commentary and redirect were not run.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json); byte_identical true, map.validate ok. Interim: pre-pass-001.
- Map: 2222 regions, 1680 labelled, 53,736 code bytes (13,224 Observed, 40,512 Static).
- Unknown ranges: none.
- Execution coverage, separate: 13,121 distinct opcodes observed, none outside static instruction starts.

## Per-bank bytes (code / data / unknown)
| bank | code | data | unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| PRG $0 | 3215 | 4977 | 0 |
| PRG $1 | 133 | 8059 | 0 |
| PRG $2 | 7464 | 728 | 0 |
| PRG $3 | 7512 | 680 | 0 |
| PRG $4 | 425 | 7767 | 0 |
| PRG $5 | 0 | 8192 | 0 |
| PRG $6 | 1036 | 7156 | 0 |
| PRG $7 | 0 | 8192 | 0 |
| PRG $8 | 4314 | 3878 | 0 |
| PRG $9 | 3752 | 4440 | 0 |
| PRG $A | 296 | 7896 | 0 |
| PRG $B | 0 | 8192 | 0 |
| PRG $C | 5037 | 3155 | 0 |
| PRG $D | 6181 | 2011 | 0 |
| PRG $E | 7009 | 1183 | 0 |
| PRG $F | 7362 | 830 | 0 |
| CHR (128 x 1K) | 0 | 131072 | 0 |
| total | 53736 | 208424 | 0 |

## Findings
- 8K bank pairs share a header id and service-jump layout; bank roles, RAM and shortcuts are in progress.md, gameplay.md and labels.
- $05A6/$05A7 is the player pose, not boss life (an error made and corrected in this round); object life is $06F0,X.
- Hidden TEST MODE (natural input) gives boss access. Milestones and recipes: analysis/scenarios.json.

## Gameplay
Seen: opening, test mode, all 20 stage ids (sampled), 8 robots and suit, game over, stage select, bosses A-F, last boss (two forms), ending, staff roll, restart.
Boss defeats used life and position RAM edits; no level or boss was beaten naturally.
Deferred: ending name entry, shop purchases, gravity rooms, natural completion.

## Lead outcomes
No leads were supplied (analysis/leads.json was empty).

## Unresolved, for commentary/redirect
- 657 code bytes with no caller found; 557 bytes of offset lists and 21 bytes of sound data unreferenced; 4,172 data bytes with no direct absolute reader. Details in investigation.md.
- Many state and handler descriptions are structural ("Case n of dispatcher"); 542 regions have no label.
- Boss D did not return to TEST MODE within about 600 frames after defeat; cause unknown.

## Tools and artifacts
analysis/tools/build_map.py apply (rebuild), stats.py, scenes.py, sweep.py, play.py. Images: analysis/evidence/.
Six snapshots kept in analysis/scratch (s2, title, debugmenu, stage00, stage13, boss3; same build only) because the drivers start from them.

## Toolkit issues (none blocking)
TI-001 NES emulator.input ignores unknown parameters; TI-002 tracing about 10x slower; TI-003 framebuffer empty right after snapshot import.
