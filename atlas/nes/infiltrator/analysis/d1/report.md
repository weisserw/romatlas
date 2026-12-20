
## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

All 1,186 internal regions carry structural evidence. 18,940 code bytes, 243,218 non-code bytes. Accepted instruction coverage 2,923 unique opcode addresses spanning 5,947 bytes, of which 3,578 have ordinary input evidence and 2,369 only debugger-assisted evidence in the retained sample. Other code is static. No editorial review claimed.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| 0 |1748|6444|8192|0|838|
| 1 |0|8192|8192|0|0|
| 2 |5819|2373|8192|0|1803|
| 3, 4 each |0|8192|8192|0|0|
| 5 |6431|1760|8191|1|1680|
| 6 through 13 each |0|8192|8192|0|0|
| 14 |2586|5605|8191|1|0|
| 15 |2356|5836|8192|0|1626|
| CHR 0 through 15 each |0|8192|8192|0|0|
| iNES header |0|16|16|0|0|

No incoming lead IDs. Baseline verified once. [Scenarios](scenarios.json) cover normal menu, password entry, base movement and inventory. Assisted experiments cover three bases across the two types of evidence, initial and final cockpit, successful landing, hero portrait and final taunt. Direct scheduled tasks bypass objectives. No proof of natural victory. Trace detail drops expected at capacity zero. All saved context sets match summary counts with no aggregate drops or budget stops. [Vector discovery](d1/vectors.json) and [control traversal](d1/static.py) inform [annotations](d1/annotate.py). Scripts document original pass, do not replay annotation against populated state.

One missing feature, no confirmed or suspected bugs. [NES-01](toolkit-issues.md) blocks physical $C00F and $1C010, two halves of ADC #1 at $BFFF in [4/6/7,5,14,15]. See [reproducer](d1/split.py), run in an empty map session. Keep both unknown. Redirect should review representation support, not infer data from an operand or count a raw emission. More gameplay cannot change this physical discontinuity.

Internal map.validate and stock validation passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. [State](state.json), [checkpoint map](../maps/pass-001.json), [generated assembly](../generated/pass-001/game.asm). Ready for full commentary. Scratch 6.7 MiB, free 23 GiB at handoff.
