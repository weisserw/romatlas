
## Pass 001 · disassembly verified

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Code 23,969. Non-code 107,119 including Data 33,237, Image 52,077, Padding 21,798, Text 7. The map covers every physical offset once, including the header. 252/252 structural annotations have Static evidence and 99 labels. Editorial work remains. Internal validation, save and export passed, [pass-001 verification](pass-001-verification.json) confirms [portable map](../maps/pass-001.json) SHA-256 f9c98bf939d77fc6e3e3a48cd4bca2cb4850f3300194c455abbe4092915360e7, [source](../generated/pass-001/game.asm) byte-identical to input 9553c2fc…b25a. No unknown ranges. No supplied lead IDs. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Sampled opcode starts |
|---|---:|---:|---:|---:|---:|
| Header |0|16|16|0|0|
|0|0|8192|8192|0|0|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|0|8192|8192|0|0|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|0|8192|8192|0|0|
|8|17|8175|8192|0|0|
|9|1603|6589|8192|0|92|
|10|1744|6448|8192|0|601|
|11|0|8192|8192|0|0|
|12|7402|790|8192|0|252|
|13|109|8083|8192|0|46|
|14|7593|599|8192|0|973|
|15|5501|2691|8192|0|721|

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document visits. Unpatched start to stage 1 then RAM-assisted stages 2–7, bosses 1 and 7, rescue, staff roll, restart as stage 8, game over and continue. 35 short sample windows (trace.py, JSON contexts and PNGs under r1), details intentionally dropped at capacity 0, aggregate drops 0. Deduplicated by physical opcode offset across contexts, 1,265 natural starts (2,588 bytes), plus 1,420 artificial-only starts (2,904 bytes), total 2,685 starts of 10,879 static starts. These counts exclude the exploratory interrupted startup trace. No inference of ordinary reachability beyond sampled play. Reproduction uses input replay, snapshots named in recipes are session-local.

[Static review](r1/review.md) documents vector, dispatch, resource and gap evidence. Next phase should review the entire current source for readable commentary and preserve the overlapping $C4CB branch. No structural lead outstanding. Free space 20 GiB, scratch 188 KiB.
