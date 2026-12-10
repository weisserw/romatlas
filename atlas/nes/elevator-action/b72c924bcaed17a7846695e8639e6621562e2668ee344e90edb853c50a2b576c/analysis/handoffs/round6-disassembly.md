# Round 6 disassembly handoff (round6-pass-001)

- Input: round5-commentary-001 (map round5-pass-001). Output checkpoint: round6-pass-001, byte-identical
  (analysis/round6-pass-001-verification.json; map sha256 7ffe375d...8016). state.json = maps/current.json (852 regions).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Code 19329 (Observed 18359 / Static 970), Data 13583, Image 8064.
- Static-only pass; no runtime. Scripts/outputs: analysis/round6/r6_apply.py, codescan.py, codescan.out; backups in analysis/round6/.

## Lead outcomes
- R7-L1: verified, applied. Consumers re-read (SpawnEnemy @PlaceEnemy/@PickX; SnapToDoorX); SpawnCycle domain 0..15 (sole writer
  NextSpawnCycle $EF54 masks #$0F); tiling asserted in r6_apply.py. Do not retry.
- R7-L2: ready, commentary only (untouched).
- Bounded check: code-operand/immediate-pair scan into every generic block found no new consumer (complements r5-a1 Data word scan).

## Region/label changes the commentary worker must adapt to
Removed map regions: id 2810 Data $F394-$F4BC (297, unlabeled) and id 2092 Data $F4BD-$F4DA (30, unlabeled).
Added (Data, Static, views []):
| CPU | phys | len | map label | note |
|---|---|---|---|---|
| $F394-$F3D3 | 29604 | 64 | EnemyDoorXTable | same name/address as existing commentary label (ann/41_bank3b.txt L F394) |
| $F3D4-$F473 | 29668 | 160 | EnemySpawnXRecords | new label; 10 x 16-byte records indexed by SpawnCycle; zero records for floors 0/24/31 |
| $F474-$F4B3 | 29828 | 64 | DoorXByFloor | commentary currently places DoorXByFloor as an inline label inside the old region; now its own region |
| $F4B4-$F4BE | 29892 | 11 | DoorXLists | new label; lists $F4B4 (fl 0, empty), $F4B5 (1-23), $F4BA (24, empty), $F4BB (25-30, term $F4BD), $F4BE (31, empty) |
| $F4BF-$F4DA | 29903 | 28 | (none) | generic $FF run, fill role not asserted |
- Commentary `L F4BD FillF4BD` (commentary/tools/ann/50_secondary.txt:185) now points inside DoorXLists (the floors 25-30 terminator);
  move it to $F4BF or drop it, and fix the "Uniform $FF run before task $2E" block comment (now 28 bytes from $F4BF).
- The header comment at ann/41_bank3b.txt ~278 ("word pointer per floor to an X list of doors usable by enemies") should describe
  the per-floor 16-byte SpawnCycle-indexed X records; SpawnEnemy's comment ("per-floor door X list") likewise.
- No code regions or other labels changed.

## Remaining residuals
Unchanged from analysis/handoffs/round5-redirect.md rejection review (970 B Static code provenance-only stubs; EnemyActionTable
80/81 extent; generic $D270, $E676, $F2EC, $F34A, $F378, $A281, $973A, $C55B; CHR routine TI-004; no ending exists).
Toolkit: no new issues found (analysis/toolkit-issues.md).
