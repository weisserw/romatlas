## Pass 002 · disassembly verified

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural classification complete. Current source commentary and final audit pending. [Pass-002 map](../../maps/pass-002.json), internal state and export share SHA-256 2a9a29ab4d65aa1309e58fed09744a8841cc858f7df864bed2fb5cad0c11c8b6. Loaded pass-001, used [API edits](apply.py), validated, saved and exported. [Verification](../pass-002-verification.json) confirms [assembly](../../generated/pass-002/game.asm) rebuilt byte-identically. Sorted by physical offset, every interval abuts the next. All 253 annotations carry Static evidence, 108 labels. Code 24,000. Non-code 107,088 includes Data 33,206, Image 52,077, Padding 21,798 and Text 7. No unknown intervals.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
|0–7 each|0|8192|8192|0|
|8|17|8175|8192|0|
|9|1603|6589|8192|0|
|10|1744|6448|8192|0|
|11|0|8192|8192|0|
|12|7402|790|8192|0|
|13|109|8083|8192|0|
|14|7593|599|8192|0|
|15|5532|2660|8192|0|

[Leads](../leads.json) verified against [redirect evidence](../redirect/r01-allocator/handoff.md) and pass-001 consumers. Context is [*,*,14,15] for fixed code with [8,9], [10,11] or [12,13] in lower slots for pairs 4, 5 or 6.

- R1-shot verified. Only [124197,124228) changed kind. Both AND 7 indices exhaust 204's first 16 bytes. Fresh decode from E515 adds 15 starts through RTS E533. E51D scans 17..31 like SpawnFan, E52C retries or restores X. Success supplies frame $94, offset index one and parent Y to E572, sharing aim and restoration. E534 begins separate setup. This corrects the overextended lookup interpretation. ID 253 is appended in store order. Sort by offset when migrating. No caller established.
- R1-layout verified. Single-index attribute loads E218/FA16 versus four shifts for patterns E1BA/FA3E agree with all seven adjacent 1:16 spans and page indices. E28C selects zero. EF1C and EF6A confirm the 28 boss IDs and two planes. F468 and stage cell decoding confirm counted pairs, leaving [F74B,F750) as distinct unassigned Data inside 240.
- R1-records verified. Checked animation and wave pair increments and FF loops, sprite count and four reads per part, FD continuation versus FE/FF stops, and duration before demo mask against the parsed intervals. E440 and B0B6 remain extra FF bytes of uncertain use. FD1D can supply duration. Preserve shared tails and interleaving in commentary.

No retry warranted absent a new caller, reference or boundary conflict. [Prior gameplay](../scenarios.json) covers stages 1–7, bosses, ending and restart. No new play or patches. Sampled starts unchanged at 1,265 natural plus 1,420 artificial-only (5,492 bytes combined) of 10,894 static starts. [Toolkit report](../toolkit-issues.md), no toolkit issues found. Free space 20 GiB and scratch 188 KiB.
