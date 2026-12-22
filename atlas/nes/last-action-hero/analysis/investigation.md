# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 disassembly — incomplete
ROM classification: 89.01% (233351 / 262160 bytes classified; 28809 bytes unknown).

Code 20405, data including header, padding and CHR 212946. All 708 regions carry evidence. Observed code bytes 9889

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1399|5341|1452|
|PRG 2|1377|4496|2319|
|PRG 3|0|5202|2990|
|PRG 4|451|5038|2703|
|PRG 5|675|4741|2776|
|PRG 6|220|6033|1939|
|PRG 7|116|5620|2456|
|PRG 8|2997|90|5105|
|PRG 9|19|6798|1375|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|1450|5438|1304|
|PRG 14|4975|0|3217|
|PRG 15|6726|293|1173|
|CHR 0–15 each|0|8192|0|

Verified raw baseline once (baseline-verification.json), then map.validate, map.save state.json, map.export ../maps/current.json, run.py checkpoint pass-001 stock validation and byte-identical ca65 rebuild. See pass-001-verification.json, ../maps/pass-001.json, ../generated/pass-001/game.asm and exact unknown complement unknown001.json (physical half-open decimal intervals). No incoming leads. Full source commentary outstanding. [Toolkit report](toolkit-issues.md) has one confirmed controller documentation/API mismatch NES-001, worked around, no blocker.

Evidence and limits

- Replay [scenarios.json](scenarios.json), [gameplay.md](gameplay.md) and scripts *1.py. Each named capture under ../traces pairs .ppm, .ram, .snap and .roots, with per-session logs for frames, banks, trace totals. Reuse snapshots locally. Initial ineffective requests in route1/branch1/natural1/patch1 normalized to neutral for replay. Actual recorded segments only as listed in scenarios.json. Timed runs used 60s or subsequently 180s per call. Zero detail capacity intentionally drops detail, aggregate_dropped 0 for accepted segments. 3860 distinct physical fetched opcode starts naturally through street combat, 4832 including artificial later stages and ending, not full execution. Effective MMC3 boot [0,1,14,15] then engine [14,8,stage,15] with audio switching. Observations use representative physical execution view per opcode, all aliases retained in roots. Natural street enemies and artificial helicopter, traffic, castle, rooftop, theater and victory text confirmed. No natural completion or boss defeat claim.
- infer1.py and ../traces/final1.log inspect reset and indirect vectors with discover_context, reconcile contextual roots to backing bytes, follow direct control flow and ordinary return continuations in same slot or stable engine slots. MMC3 control values $46/$47 select C/A slot writes ($F05A/$F068). Static paths are structural, with slot-preserving contract on return. F108 active object dispatch uses X type and $57 slot. Added stable-window handlers with coherent slot array operations or return to F118, left ambiguous C-window selectors for redirect. Branch diamonds use BIT abs to consume alternate two-byte loads. Observed dual starts physical 5376/7, 1D046/7 and 1FC5C/D canonicalized to BIT, with alternate entries in roots. Candidate conflicts in final1.log are related skip idioms, not proof against alternate starts. Preserve both interpretations in commentary where relevant.
- map1.py and evidence fields document high-confidence structural roles. Header sizes and CHR storage, RNC chains bounded by packed lengths, palette groups, vector block, uniform FF bank tails and stage zero runs checked against code. Stage DD00/DE00 split pointers have stride 16, with grid-to-tile consumers at $8070 onward and $F9E4 onward, $DF00 flags. Prefix bounds from first pointed block and repeated grid rows, block data through max grid index. Later pointer slots overlap code, so no unconditional 256-block allocation. Bank 12 has repeated control/value pairs, offset runs and FF-separated streams throughout, adjacent bank 13 engine. No finer sound schema assumed. Generic run meaning unresolved. Static confidence .91–.97, observed 1.0. No executed-vs-data collisions retained.
- Next redirect should derive per-stage object handlers via stores to $0280,X, stage selector and F11E/F154 split table, checking F118 continuations and stage-specific jumps. Inspect stage initialization at $ECDB/$EE62/$FF23 and pointers for attributes following block data. Tailor later boss position/actor probes using levelN.snap once trigger contracts identified. Separate repeated data from interleaved code, especially PRG 3, 8 and 14. Address BIT overlaps by reviewing competing canonical encodings. Repetitive neutral/early movement and same scene probes offer diminishing returns. Connected bank contracts, residual structure and deeper triggers require redirect research.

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

Round 2 [redirect review](redirect002.md) resolved no additional bytes. See [coordinator assessment](progress.md) for stopping rationale and [scenarios](scenarios.json) for artificial ending chains.

## Round 3 disassembly — pass-003 complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262,158 bytes (32,298 code and 229,860 other). The user explicitly authorized a batch exception to structural proof only for the two singletons below. Any mismatch or a total above ten bytes required a stop. No new structural proof or execution evidence was added. Observed code remains 11,016 bytes. The data total including both exceptions is 229,862.

Independent physical coverage checks of the [prior state](state-before-pass-003.json), export and [pass-002](../maps/pass-002.json) agreed on exactly [[63259,1],[124323,1]] in decimal offset and length including the header. The [terminal review](terminal-review.md) found an ambiguous $60 after each unconditional jump, before a separate entry. Neither a return instruction nor residue was established. Physical [63259,63260) in PRG 7 at $D70B and [124323,124324) in PRG 15 at $E593 alone received generic Data via map.annotate, provenance Manual, confidence 0, meaning unknown. No labels, execution views or reachability claims were added.

|Physical bank|Code|Other evidence|Manual fallback|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 0|0|8192|0|8192|0|
|PRG 1|2086|6106|0|8192|0|
|PRG 2|2789|5403|0|8192|0|
|PRG 3|1857|6335|0|8192|0|
|PRG 4|2360|5832|0|8192|0|
|PRG 5|2160|6032|0|8192|0|
|PRG 6|1355|6837|0|8192|0|
|PRG 7|1650|6541|1|8192|0|
|PRG 8|3753|4439|0|8192|0|
|PRG 9|142|8050|0|8192|0|
|PRG 10|0|8192|0|8192|0|
|PRG 11|0|8192|0|8192|0|
|PRG 12|0|8192|0|8192|0|
|PRG 13|1450|6742|0|8192|0|
|PRG 14|5774|2418|0|8192|0|
|PRG 15|6922|1269|1|8192|0|
|CHR 0–15 each|0|8192|0|8192|0|

[Lead history](leads.json) retains nine verified groups and r001-review blocked on interpretation. The exception resolves the mapping decision only. No ready leads, repeated gameplay, RAM edits or renewed investigation. Reopen the interpretation only with new independent evidence as described in [redirect 002](redirect002.md). [Toolkit issue](toolkit-issues.md) NES-001 remains nonblocking with the array input workaround.

map.load and map.validate passed. After annotation, validation, save and export, all 949 earlier regions matched exactly. The [checkpoint](../maps/pass-003.json), internal state and [current export](../maps/current.json) match byte for byte. [Checkpoint verification](pass-003-verification.json) passed stock validation and confirmed a byte-identical [source](../generated/pass-003/game.asm) rebuild against the unchanged ROM SHA-256. Editorial verification for this checkpoint is pending.
