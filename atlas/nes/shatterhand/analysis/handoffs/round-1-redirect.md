# Round 1 redirect handoff

Input: pass-001 (Shatterhand, US). Every byte was already classified, so this pass tested correctness. Map, state, commentary, source, ROM and toolkit were not changed. Attempt: analysis/redirect/round-1-integrity/.

## Result
The code/data split holds: 20 bytes should change kind (12 of them a judgement call). Most corrections concern boundaries and role texts. 12 leads are ready in analysis/leads.json; proposal.json has every exact region.

| lead | CPU range (file) | change |
|---|---|---|
| r1-attract-states | $0E:CCF3-CCF6 (1CD03-1CD06) | Code to Data, state table |
| r1-wallspark-vector | $06:8079-807B (0C089-0C08B) | Data to Code, live JMP $859A |
| r1-leap-table-head | $02:9F7F (05F8F) | Data to Code, RTS; the table starts at $9F80 |
| r1-null-slots (optional) | $02:8007, $08:801C, $04:8037-803C | Data to Code, JMP $0000 slots |
| r1-ending-text-split | $06:82A9-82E6 / 82E7-846F | 31 pointers, not 29 |
| r1-vram-records | $05:A633-A639, $05:A752-A75C | record 0 renamed; record 24 rejoined |
| r1-spawn-partition | $09:AFB1-BE43 | 20 regions become 32: 12 header tables, 12 point arrays, 8 room maps |
| r1-inline-lists | 6 lists, 24 bytes | terrain-break lists |
| r1-inline-palettes | 10 words | read with banks $0A/$0B; $D42A, $D6F6, $E0A2 point to $0A:83C0, $8380, $8010 |
| r1-replacement-role | 12 tables, 1,321 bytes | look of an intact tile, not of a changed one |
| r1-attack-boxes | $0D:B903-B932 / B933-B93E | box offsets / object entries |
| r1-role-labels | labels.json | names that do not match the code |

`propose.py` checks these against the ROM and a corrected tracer run (no conflicts). `dryrun.py` loads them in memory: 2,238 regions, valid, 0 unknown. Export and byte-identical rebuild were not run.

## Answers
- Boss D returns to TEST MODE about 720 frames after the last hit. The earlier watch was about 630 frames.
- Effects $15/$17 and BGM $0B are never requested in play. SOUND TEST and BGM TEST play them with pad input only.
- $6E has two readers and no writer except memory clears. $05E6/$05E7 have one writer and no reader. Both are static results.

## Gameplay
Visited with RAM edits: stage clear to area select, three purchases, reversed gravity in stage $07, ending name entry after the staff roll, boss D's end. The gravity flip in boss B's room used pad input from TEST MODE.
Not done: a level or boss without RAM edits (long manual play, no map gain expected); the stage-specific shop tile (tried once in stage $07, wrong column).

## Rejection review
1. Claim: the 657 uncalled code bytes are data. Evidence: each fragment uses known object or player fields, calls known helpers and ends cleanly. Competing reading: tables that happen to decode; no reader points into any of them. Decision: code is supported, reachability is unproven. $06:859A-85D7 leaves this group through $06:8079.
2. Claim: the 557 bytes of offset lists are unrelated data. Evidence: 30 gaps are each filled exactly by count-prefixed lists. Decision: format supported, use unproven.
3. Claim: $00:9872 (21 bytes) is a music sequence. Evidence: valid commands up to the next stream, starting with an end mark. Competing reading: leftover bytes. Decision: Data is safe; "music" stays an inference.
4. Claim: state $08 has a handler at $D1C9. Evidence: palette bytes, no writer. Decision: rejected; the slot is unused as far as static reading shows.
5. Claim: more data hides code. Evidence: strict and relaxed decoding gave 4 and 86 hits, all tiles, attributes, music or records; the edge checks gave the two known cases. Limit: observed data reads could not be compared with the map, because the trace keeps opcodes only.

## Next
One disassembly round is warranted to apply the batch, then commentary for the changed regions only (spawn data, tile tables, leap table, two vectors). No open lead needs another redirect investigation.
