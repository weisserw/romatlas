# Disassembly progress

- Current phase: none. Round 2 (fallback annotation, commentary, final editorial audit) is finished; ready for archive. Current checkpoint: `pass-002-fallback`.
- Current counts: 262156 bytes evidence-backed, 4 bytes user-authorized fallback Data (not proven), 0 unknown. See "Round 2: user-authorized fallback" at the end.
- The Round 1 and Terminal handoff sections, including the per-bank table, describe `pass-001`.

## Round 1
- Round 1 ended as a justified TERMINAL INCOMPLETE; at that point 4 bytes were unknown. Input: raw ROM; baseline created and verified (analysis/baseline-verification.json).
- Phases run by separate sequential workers; the coordinator updates this header.

- Disassembly pass finished: checkpoint `pass-001` (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json), byte_identical true.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

The percentage is rounded: the ROM is NOT complete while 4 bytes are unknown. Status: incomplete.

Unknown (4 bytes): A:8B29-8B2A (`60 60`, L-001), B:B3EA (`60`, L-002), E:DAD0 (`60`, L-003). Each is a possible unreferenced RTS, which evidence-policy.md does not accept as code on its own.

Execution coverage (separate metric): 9444 of 13590 statically decoded instructions were fetched in traces, mostly in RAM-patched scenarios. All 9444 were instruction starts in the static traversal (0 contradictions). Regions fetched in full: 6596 of 28586 code bytes.
Map: 2099 regions, 1945 labelled. Leads: L-001 to L-013 in analysis/leads.json (L-004 and L-006 to L-013 resolved, L-001 to L-003 blocked, L-005 deferred). Toolkit: no toolkit issues found.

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

### Rebuild
`python3 analysis/tools/build_map.py` dry run; `... build_map.py write` rebuilds analysis/state.json and maps/current.json from scratch. It replaces later manual annotations, so extend the script or stop using it once the map is edited by hand.
Emulator: `repl.py` daemon and `rc.py` client; start state traces/snap-map.json.


## Terminal handoff
- ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown). Rounded; not complete.
- Unknown: A:8B29-8B2A, B:B3EA, E:DAD0. The coordinator checked the rejection review in analysis/handoff-r1-redirect.md against the primary files and accepts it: an unreferenced return opcode is not enough under evidence-policy.md, and no further test inside this ROM is known. No ready lead remains, so no second round was started.
- Commentary: commentary.py audit passes (2102 regions, 1417 units), byte-identical, reading copy refreshed. See commentary/editorial-audit.md and commentary/uncertainties.md.
- Phase handoffs: handoff-r1-disassembly.md, handoff-r1-commentary.md, handoff-r1-redirect.md, handoff-r1-editorial.md. Leads: analysis/leads.json.
- Archive: archive-options.json is ready and an archive dry run passed. Archiving itself was not authorized and not done.
- Gameplay was mostly RAM-patched; no full unpatched playthrough. See analysis/scenarios.json.

## Round 2: user-authorized fallback
The user authorized a batch exception to structural proof for the last 4 unknown bytes only. They are now generic Data, meaning unknown. **These 4 bytes are not proven**: whether they are RTS code, filler or data is still unresolved. No new evidence was gathered.

| Region | PRG | Physical offset | Bytes | Lead | Prior ambiguity |
|---|---|---|---|---|---|
| 2100 | A:8B29-8B2A | 84793 | 2 | L-001 | two unreferenced RTS, or filler after the sound data |
| 2101 | B:B3EA | 95226 | 1 | L-002 | unreferenced RTS after a tail JMP, or filler |
| 2102 | E:DAD0 | 121568 | 1 | L-003 | unreferenced RTS after a tail JMP, or filler |

All three: kind Data, provenance Manual, confidence 0, no label. The review of the ambiguity is in analysis/handoff-r1-redirect.md.

- Counts: 262156 bytes evidence-backed, 4 bytes fallback Data, 0 unknown (262160 total). Map: 2102 regions, 1945 labelled.
- Checkpoint: `pass-002-fallback` (maps/pass-002-fallback.json, generated/pass-002-fallback, analysis/pass-002-fallback-verification.json), ok and byte_identical true. Map sha256 `fd6d34ac2dbf0c0b9de9dd548ced04ceea81fc5347d126e64ec63be8d9392990`.
- Compared with pass-001: three regions added, no existing region changed.
- The per-bank table above is round 1. Only these rows change:

| Bank | Classified | Code | Data (of which fallback) | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|---|
| PRG A | 8192 | 1256 | 3628 (2) | 3308 | 0 | 0 | 0 |
| PRG B | 8192 | 2599 | 3254 (1) | 2230 | 0 | 109 | 0 |
| PRG E | 8192 | 7121 | 1071 (1) | 0 | 0 | 0 | 0 |

- Caution: do not run `build_map.py write`. It rebuilds the map from scratch and would drop these manual annotations.
- The disassembly worker did not touch commentary/; the commentary phase below brought it up to date.

### Round 2 commentary and final handoff
- Input and output map: `pass-002-fallback`, unchanged. The round 1 commentary is preserved in analysis/round-1/commentary; commentary/ has a fresh baseline with the earlier work carried over.
- Two wrong comments corrected and 11 stage comments added. Strict audit passes: 2102 regions, 1417 units, byte_identical true. Handoff: analysis/handoff-r2-commentary.md.
- No redirect pass in round 2: nothing is unmapped, no new lead is ready, and the user excluded further open-ended research. The rejection review in analysis/handoff-r1-redirect.md stands for L-001 to L-003.
- ROM classification: 100.00% (262160 / 262160 bytes mapped, 0 unknown). Of these, 262156 have evidence and 4 are mapped only by the user-authorized fallback. This is not a fully proven classification.
- archive-options.json selects the handoffs, holds the fallback record and omits the superseded round 1 commentary copies. No archive was made in round 2.
- Toolkit: no defects blocking the work; one checker note in analysis/toolkit-issues.md.
