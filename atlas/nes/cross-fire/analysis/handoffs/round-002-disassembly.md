# Round 2 disassembly handoff

Input: pass-001 (analysis/state.json restored via map.load). Output checkpoint: **pass-002** (maps/pass-002.json,
generated/pass-002, analysis/pass-002-verification.json; map sha256 2c4a12c22a7e92d54df94cee3067bd7981a4bd5e81f0acf9f8d050a939b97de6).
Verification: map.validate OK; `run.py checkpoint pass-002` byte_identical=true. maps/current.json exported (== pass-002).

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Status: pass complete, ROM **incomplete** (1 unknown byte; rounded 100.00% is not completion).

## Per bank (bytes)
| Bank | Code obs | Code static | Data | Unknown |
|---|---|---|---|---|
| hdr | 0 | 0 | 16 | 0 |
| 0 | 3998 | 3085 | 1109 | 0 |
| 1 | 2092 | 2890 | 3210 | 0 |
| 2 | 2555 | 813 | 4823 | 1 |
| 3 | 0 | 0 | 8192 | 0 |
| 4 | 0 | 0 | 8192 | 0 |
| 5 | 0 | 373 | 7819 | 0 |
| 6 | 3372 | 166 | 4654 | 0 |
| 7 | 663 | 80 | 7449 | 0 |
| 8 | 0 | 0 | 8192 | 0 |
| 9 | 0 | 1269 | 6923 | 0 |
| 10 | 1253 | 3370 | 3569 | 0 |
| 11 | 488 | 4078 | 3626 | 0 |
| 12 | 466 | 605 | 7121 | 0 |
| 13 | 0 | 0 | 8192 | 0 |
| 14 | 4314 | 1589 | 2289 | 0 |
| 15 | 4307 | 2165 | 1720 | 0 |
| CHR | - | - | 131072 Image | 0 |
Totals: Code 43991, Data 87096, Image 131072; 1348 regions.

## Remaining unknown ranges
- bank 2 CPU $8E6E (physical 20094, 1 B, context [2,3,14,15]): lone RTS between observed RTS $8E6D and
  SpawnSetChrBank $8E6F; no word/immediate/relative-branch reference (L-R2-001, blocked).

## Lead outcomes
- L-RD1-001 verified: 61 ranges annotated (592 B code, 1059 B data) by analysis/tools/r2_apply.py; G3/G5 no-caller code
  (286 B) reviewed with d65 and annotated as Static structural claims (reachability unresolved, not claimed dead).
- L-RD1-002 verified: 4 boundary corrections (52 B code->data); EnemyShotHandlers/BossB_Init/BossA_Init split.
- L-RD1-003 verified: 16 regions re-annotated with table references; far boss stubs labelled.
- L-RD1-004 partially verified: boss B spawned (col 118-126, traced r2_bossB); A/F/G not spawned (L-R2-003).
- New: boss E reached (S14) via $0300=$20/$0422=0 in round 4 (natural trigger = auto-scroll end bank0 $95E3, L-R2-002).
- 63 Static code regions promoted to Observed (all instruction starts fetched; artificial-only ones say so).
- L-R1-009: $38 bit0 RAM test inconclusive (stays ready). L-R1-008 deferred (no unknown bytes depend on it).

## Commentary notes
New labels in map: EnemyShotHandlers, BossA/B/D/F/G_Init, Far_BossA..G_Init, BcdSubtract, RetreatColumnRing,
PaletteFlashTables, FallAnimByWeapon, JumpAnimByWeapon, BlinkDurationTable, ItemAnimByRound, SoundCommandTable,
PalEditCursorPos, BossA_FlashSprites, EnemyAiScriptTables. Commentary overlay comments for the 61 former
"Unknown bytes" ranges and the 4 boundary corrections need refreshing against pass-002.

## Toolkit
No new toolkit issues; TK-001..TK-004 unchanged (2 missing features, 1 performance missing feature, 1 minor suspected bug), none blocking. See analysis/toolkit-issues.md.

## Disk
~1.9 GB free. New: analysis/snapshots/r2_bossE_artificial.snap.json (5 MB), 4 small PNGs in analysis/scratch; no traces.
