# Final acceptance handoff

Status: editorial review complete; verify, read and audit pass. One item is not done: `analysis/scratch/` was not emptied.

## Not done: scratch cleanup
A combined command that included `rm -rf analysis/scratch/*` was refused by the permission system. The deletion was not retried.
Eight files remain: bg.png, compact.txt, meta.png, mt.png, mt.py, sheet.py, z.png, z.py. No retained record cites any of them, so they can be deleted.
Keep the empty directory: analysis/tools/play.py and rpc.py write their output there.

## Redirect corrections
All eight were checked against the redirect evidence and applied, along with the uncertainties.md changes:
EnemyShotLimits, RunObjects, CheckRivalPath, SpawnEnemyShot, SpawnSplitShot with SpawnRadialShots, SpawnObjects, EscapeJetSpriteA, DevelopmentLeftovers.

## Further findings and fixes
Wrong explanations:
- UpdatePlayer: hitting a wall costs two energy per hit, every two or three frames, not every frame. Emulator check.
- UpdateRaptor: the attack test holds for two frames, so a leap can fire two shots, not one. Emulator check.
- UpdateDinosaurTank: it is drawn every frame. Only path movement is limited to odd frames.
- TitleFrame: input is ignored whenever FrameCounter is below 16, not only at the start.
- UpdateRivalDriving: the chase step still runs after a bump.
- BlankScoreTiles: seven blanks are drawn, not eight.
- Object position: ObjY is the top of the lowest sprite row, not the lower-left corner. The score-caption note relied on the old reading.
- Reset, LoadPalette, ScrollObject, TestPlayerProximity, the spawn-list ending and the push distance in StartBikeKnockback: wording corrected.

Missing explanations:
- SpawnObjects: a new bug. A rival or tank skipped by its limit still leaves its type in the unused record and is updated. A skipped rival explodes and adds 300 points; a skipped tank lingers at the top edge. Emulator check.
- InitApu: the operand was shown as `CpuVectors+-57322`. It is $2010, a PPUCTRL mirror, and is now `PPUCTRL+$10` with a note.
- Added notes on the shared stage counter, the player lookup fallback, the invulnerable bike's contacts, the game-over mode bits and the untested last 16 pixels for shots.

Names and constants: `@leaveTitle` is now `@checkModeChange`. Added PLAYER_MIN_Y, PLAYER_MAX_Y, TOP_WALL_LIMIT, BOTTOM_WALL_LIMIT, WALL_DAMAGE, AVOID_UP_MIN_Y, AVOID_DOWN_MAX_Y and RESTART_DELAY_END. One comparison now uses MODE_ATTRACT.

Review references: the Area 2 and 3 map and spawn entries pointed at Area 1. build_source.py now points each entry at its own label. All 273 unit references land on their labels.

New evidence: analysis/redirect/final-checks/checks.py and checks.json. These are bounded runs from patched RAM states; none of the new findings was looked for in unpatched play.

## What was read
- In full: all 4,909 instructions in 155 routines, all routine and data headers, the RAM and constant definitions, and the small tables between routines.
- By script: course-map ID ranges and finish cells; spawn order, types and even positions in the fast half; lowest sprite offsets; review references.
- Sampled: metatiles, collision boxes, sound effects, songs. Metasprite names were compared with one rendered sheet.
- Not judged entry by entry: map cells, metatiles, spawn placements, individual sprites, notes, CHR tiles.

## Verification
- verify: ok, byte_identical true. read: ok. audit: ok, 257 regions, 273 units, editorial_audit true (commentary/audit.json).
- game.asm SHA-256: 1116ab27b9c3c478573da6599bed17fc20e3bc51ec0a37f0b33e314824ddd821
- input/game.nes hash matches workspace.json.
- analysis/state.json and maps/current.json validate and are identical to maps/pass-001.json (SHA-256 f1187b03bcff71134e1ae5e5944358c258189356db9f09007d1b01bf32f5cb40).
- check_map.py: contiguous, and all 4,909 discovered instructions lie inside Code regions.
- build_source.py keeps editorial_audit; it rewrites only game.asm and the review entries.

## Documents
Updated: commentary/progress.md, commentary/uncertainties.md, analysis/investigation.md, analysis/gameplay.md.
For the coordinator: the lines above the Coordinator log in analysis/progress.md still say the final audit is pending. I left that file alone.

## Remaining uncertainties
Original object names; the purpose of $9FC3-$9FC4 and of three caller-less routines; most fields and the origin of DevelopmentLeftovers; whether $2010 was meant to be $4010. Details: commentary/uncertainties.md.

Only processes started by this worker were stopped, by closing their input.
