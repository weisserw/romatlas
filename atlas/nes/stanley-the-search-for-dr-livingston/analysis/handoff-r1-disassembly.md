# Handoff: round 1 disassembly

- Scope: whole ROM, static analysis plus broad patched gameplay. Status: incomplete (4 bytes unknown).
- Checkpoint: `pass-001`, validate ok, verify ok, byte_identical true.
- ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
- Execution coverage (separate metric): 9444 of 13590 statically decoded instructions were fetched in traces, mostly in RAM-patched scenarios. All 9444 were instruction starts in the static traversal (0 contradictions). Regions fetched in full: 6596 of 28586 code bytes.

| Bank | Classified | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|---|
| Header | 16 | 0 | 16 | 0 | 0 | 0 | 0 |
| PRG 0 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 1 | 8192 | 0 | 7945 | 0 | 0 | 247 | 0 |
| PRG 2 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 3 | 8192 | 1033 | 6938 | 0 | 0 | 221 | 0 |
| PRG 4 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 5 | 8192 | 55 | 8085 | 0 | 0 | 52 | 0 |
| PRG 6 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 7 | 8192 | 0 | 7979 | 0 | 0 | 213 | 0 |
| PRG 8 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 9 | 8192 | 0 | 8047 | 0 | 0 | 145 | 0 |
| PRG A | 8190 | 1256 | 3626 | 3308 | 0 | 0 | 2 |
| PRG B | 8191 | 2599 | 3253 | 2230 | 0 | 109 | 1 |
| PRG C | 8192 | 3420 | 4772 | 0 | 0 | 0 | 0 |
| PRG D | 8192 | 5551 | 2614 | 0 | 0 | 27 | 0 |
| PRG E | 8191 | 7121 | 1070 | 0 | 0 | 0 | 1 |
| PRG F | 8192 | 7551 | 626 | 0 | 0 | 15 | 0 |
| CHR 128K | 131072 | 0 | 0 | 0 | 131072 | 0 | 0 |

## Findings
- Game: Stanley: The Search for Dr. Livingston (MMC3). See analysis/gameplay.md.
- All 62 rooms loaded, all 59 doors reached their table target, ending and credits seen both by patch and by typed password. See analysis/scenarios.json.
- Late-game chain confirmed in pieces: enemy 5A -> `$AD` -> event B quake -> ending.

## Unresolved
- Unknown (4 bytes): A:8B29-8B2A (`60 60`, L-001), B:B3EA (`60`, L-002), E:DAD0 (`60`, L-003). Each is a possible unreferenced RTS, which evidence-policy.md does not accept as code on its own.
- L-004 (semantics of neutral labels) and L-005 (generic Data without a reader). Labels cover structure and mechanics; most routines have no prose commentary.

## Deferred
- Start-to-finish play without patches and defeating large enemies in combat: long manual play, no expected byte gain.
- Per-tile CHR description: commentary work.

## Caution
- build_map.py rebuilds the map from scratch and would drop later hand annotations.
