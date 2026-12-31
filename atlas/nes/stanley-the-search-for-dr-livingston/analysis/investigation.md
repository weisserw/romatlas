# Investigation ledger

## Round 1, disassembly pass (checkpoint pass-001)

### Method
- Code: bank-aware traversal from the vectors, three NMI handlers and every dispatch table (analysis/tools/roots.json, flow.py). All bank selects and indirect jumps in it were resolved; no illegal opcodes, overlaps or code/data conflicts.
- Data: each structure is parsed the way its consumer reads it (analysis/tools/data.py). Extents were checked by contiguity with the next structure and by table counts.
- CHR: 128 pages of 1 KiB, PPU-only on MMC3, classified Image with the static selectors found. Tile contents are not individually described.
- Cross-check: analysis/tools/crosscheck.py compares traced opcode starts with static code. Execution coverage (separate metric): 9444 of 13590 statically decoded instructions were fetched in traces, mostly in RAM-patched scenarios. All 9444 were instruction starts in the static traversal (0 contradictions). Regions fetched in full: 6596 of 28586 code bytes.

### Unknown and weak spots
- Unknown (4 bytes): A:8B29-8B2A (`60 60`, L-001), B:B3EA (`60`, L-002), E:DAD0 (`60`, L-003). Each is a possible unreferenced RTS, which evidence-policy.md does not accept as code on its own.
- Generic Data at confidence 0.8, no reader found and unused status not claimed: see L-005.
- A:8CEC-8CF1 is Code at confidence 0.9 without a known caller: it duplicates the operation just before `JMP $8CF2` and falls into proven code.

### Corrections made during the pass
- The first area tour walked out of the entry edge and re-entered; its results were discarded and the tour was rerun walking inward.
- Labels were rechecked against disassembly. Two did not match an entry point and several overclaimed; they were removed, made neutral or corrected (for example the shield/strength pickups had been swapped, and event 9 is not a raft).
- Two single RTS bytes first treated as code were returned to Unknown under evidence-policy.md.

### Open questions
- L-004: meaning of player states 7/18/22, projectile type 4 and platform types 5/6.
- Rooms 21 and 2C-2E render garbled when forced; they look like placeholders, but that is an inference.
- No external sources were consulted.

### Per-bank counts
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

## Round 1, redirect pass (attempt r1-a1, input pass-001)
- Files: analysis/redirect/r1-a1/. Handoff with the review of the 4 unknown bytes: analysis/handoff-r1-redirect.md.
- Unknown bytes: no proposal. A census of JMP followed by $60 has 28 proven RTS, all referenced, and 1 data byte, so it does not settle B:B3EA or E:DAD0. 60 60 at A:8B29 does not fit the sound data, but that does not prove code.
- L-006 to L-013 answered with patched runs and static lists of writers. 10 comment corrections are in leads.json.
- Four large enemies defeated with real attacks after lowering their health. All seven passwords accepted.
- Corrections made during the pass: the slot 0 crocodile run ended by a second crocodile in slot 7, so its death is not counted for slot 0. The first keeper run did not trigger the gift and was repeated. The first room $3B run started with a dying player and was repeated.
- Tracing every frame was too slow (about 1050 s for three areas); untraced sampling replaced it.

## Round 2, user-authorized fallback (checkpoint pass-002-fallback)
- A:8B29-8B2A, B:B3EA and E:DAD0 (4 bytes, L-001 to L-003) are now generic Data, provenance Manual, confidence 0, no label. The user authorized this as a batch exception to structural proof.
- This is not a finding. No new evidence was gathered, and RTS code, filler and data all remain possible. The leads stay blocked.
- Counts: 262156 bytes evidence-backed, 4 bytes fallback Data, 0 unknown. The per-bank counts and unknown list above are from round 1; updated rows for PRG A, B and E are in analysis/progress.md.
- Caution: `analysis/tools/build_map.py write` would drop these manual annotations.
