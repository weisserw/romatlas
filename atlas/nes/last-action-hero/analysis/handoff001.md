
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
