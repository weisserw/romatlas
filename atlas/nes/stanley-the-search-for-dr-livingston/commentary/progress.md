# Commentary progress (round 2, final)

State: finished. Baseline: `pass-002-fallback`. Map: 262156 bytes evidence-backed, 4 bytes user-authorized fallback (not proven), 0 unknown.
The round 1 commentary is kept in `analysis/round-1/commentary`. Its notes, tools, source and review were carried over; no existing region changed.
What was read and changed is in `editorial-audit.md`, open meanings are in `uncertainties.md`.

## Where to look in source/game.asm
- Fallback notes: lines 15649, 19867 and 34581.
- Routines that can be followed from inputs to effects: ApplyCheckpoint 4698, RunDialogScript 15774, SpawnPlatforms 19369, ScanSpawnColumns 22294, LoadRoom 33327, FetchMetatile 33751, UploadColumn 33889, ProbeTerrain 39348, UpdateDynamicTileSlots 39641.

## If something is edited again
1. Edit `notes/*.txt` (syntax in `tools/README.txt`), not `source/game.asm`; gen.py overwrites the source.
2. `bash commentary/tools/build.sh BANKS` renders and verifies.
3. `python3 commentary/tools/scan.py` lists address-like names, bare numeric operands and long stretches without comments.
4. `python3 commentary/tools/review.py` refills review.json and resets the editorial audit to pending. Read what you changed first, then set `editorial_audit` again.
5. `python3 /root/romatlas/scripts/commentary.py read .`, then `verify .` and `audit .`
