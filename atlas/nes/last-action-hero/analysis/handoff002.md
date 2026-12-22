## Pass 002 disassembly — incomplete
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Code 32298, data including header, padding and CHR 229860. All 949 regions carry evidence. Observed code bytes 11016

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|2086|6106|0|
|PRG 2|2789|5403|0|
|PRG 3|1857|6335|0|
|PRG 4|2360|5832|0|
|PRG 5|2160|6032|0|
|PRG 6|1355|6837|0|
|PRG 7|1650|6541|1|
|PRG 8|3753|4439|0|
|PRG 9|142|8050|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|1450|6742|0|
|PRG 14|5774|2418|0|
|PRG 15|6922|1269|1|
|CHR 0–15 each|0|8192|0|

[Checkpoint verification](pass-002-verification.json) passed stock validation and byte-identical rebuild against workspace SHA-256 after map.load of pass-001, map.annotate, validate, save and export. [Frozen map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [lead dispositions](leads.json), [intervals](redirect/r001/intervals.json), [evidence](redirect/r001/notes.md), [independent checks](check2.py), [annotation rules](map2.py). New classification 28807 bytes, all nine ready leads verified. [Toolkit report](toolkit-issues.md) has one confirmed controller documentation/API mismatch NES-001 with working array input, no blocker or new finding. Commentary and final audit pending.

Reused [scenarios](scenarios.json) through all stage selectors, victory text and late events. No new RAM edits or replay. Further movement, forcing isolated returns or repeating empty/no-op lists offers little discrimination. Natural boss outcomes and later progression unproved. Across traces/*.roots 3860 natural opcode starts, 6331 including artificial, 12979 unique instruction bytes. Map Observed count above includes only regions recorded that way. Prior Static regions retained even where later traces add coverage. All Observed canonical starts matched roots, 545 newly covered starts from r001 within prior gaps. Keep alternate entries and their prior trace evidence when reviewing BIT. Each of the 20 new prefixes has direct flow into both BIT and the alternate load at +1. Repartitioned adjacent ranges without extending Observed attribution to unfetched prefixes.

- r001-handlers and engine verified from [action stores](redirect/r001/audit.txt), [callbacks](redirect/r001/events.txt), [saved probes](redirect/r001/results.txt) and routine contracts. Independent direct branch/call/jump/fallthrough audit found no missing local successors including BIT overlaps. Cross-window stage transfers require selector mapping. Slot and sprite offsets, F118 exits, allocation loops and repeated timer updates match dispatch families. 4:D522 accepted Static with lower confidence. At D4F9 action 36 sets slot index, D506 branches over the motion arm to D525. D51F tails to F247 which propagates deltas then jumps F118. D522 occupies exactly the remaining three bytes with that same specific continuation, also used in D267 slot logic. Encoding the independently predicted loop target at that boundary is stronger than a generic lone return. No path to D522 asserted. 5:DBDB complementary CLC/RTS after SEC/RTS matches the paired exits at BF12 and 9163. At 14:8891 CLI follows bank 9 selection, with saved bank restored on both exits. F827 interrupt frame and F076 setter quartet independently coherent.
- r001-events and directory verified by walking all eleven split stage pointers with 18-byte stride, +7/+8 bank fields, F69D/F6A8 starts, five-byte records to FF and mapped callback starts. FD25 word groups, parallel grid fields with RAM exceptions, packed screen pointers and FE29/FE46 palette targets agree with consumer strides. r001-raw verified by LoadExtraBackground mapping 9 at A000 and CopyNametable reading four pages from index 7 A94B. Prior zero spans retained.
- r001-stageData and commonData verified by [reference review](redirect/r001/refs.txt), local boundaries and repeated Y/tile/attribute/X records, split addresses, signed samples with exact 128-byte repeat, indexed masks, zeros and final ASCII k. Separated stage colors at directory targets with eight four-color groups each. Mixed indexes, tile fields and frame areas classified broadly where finer semantics or row counts uncertain. r001-sound verified under [14,12,13,15] by aligned parameter arrays, C8FD directory spacing and six 34-word columns containing only nulls or A/B addresses. Static .88–.95 on new inferences, Observed 1.0.

[r001-review residuals](unknown002.json) blocked. Physical [63259,63260) at 7:D70B and [124323,124324) at 15:E593 each contain 60 after an unconditional tail jump to D676 or 83A3 and before a distinct entry. No direct incoming edge or little-endian target word in PRG. All nine other canonical JMP immediately followed by RTS examples have independent incoming edges to RTS, including 8:BE84 and 14:8A49. D6EB targets D70C, bypassing D70B. Both tails already return, so neither caller stack nor adjacent branch requires this byte. A stranded epilogue is plausible but indistinguishable so far from a residue. Absence of a caller alone does not decide this. Redirect should assess any independent structural analogy, split target or offset-based entry. Avoid repeating direct scans without new premises. Physical intervals are decimal half-open. Rounded percentage does not imply completion.
