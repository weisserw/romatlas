
### D1 pass-001 handoff — incomplete

[Verification](pass-001-verification.json) confirms a byte-identical [assembly rebuild](../generated/pass-001/game.asm) against input SHA-256 a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. map.validate, map.save and map.export succeeded. [Internal state](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-001.json) match SHA-256 47e206c7d211987185e3db6bfab89bd860f4ab7717b45e7d4119870556314762. The [baseline](baseline-verification.json) was independently verified first.

[Investigation](investigation.md#d1-structural-batch) documents reset aliases, inline dispatch, data review, ambiguous residuals and confidence limits. [Gameplay](gameplay.md) and [scenarios](scenarios.json) record normal and artificial routes including live USSR play, Brazil kickoff, victory and cast. Sampled ROM starts 5120 unique, 4267 natural plus 853 artificial-only. No incoming leads. Every mapped region has evidence. Full readability and editorial coverage are deferred to commentary. Review overlapping BIT entries using the alternate paths recorded in the evidence. Redirect should test alternate carry and constant-return contracts in pair 0, the null JMP interface slot and three isolated returns in pair 5. No independent entry or format proof yet for these residuals. Whole-ROM classification remains incomplete despite rounding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

Internal map, 1139 regions with evidence. Code 37403, data including header and CHR 224746. Regions with Observed provenance cover 10473 physical bytes.

|Physical unit|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7647|543|8190|2|
|PRG 1|5884|2305|8189|3|
|PRG 2|4740|3452|8192|0|
|PRG 3|26|8166|8192|0|
|PRG 4|2542|5650|8192|0|
|PRG 5|26|8166|8192|0|
|PRG 6|1110|7082|8192|0|
|PRG 7|173|8019|8192|0|
|PRG 8|2553|5639|8192|0|
|PRG 9|400|7792|8192|0|
|PRG 10|3530|4656|8186|6|
|PRG 11|1957|6235|8192|0|
|PRG 12|6763|1429|8192|0|
|PRG 13|26|8166|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|26|8166|8192|0|
|CHR 0 (4 KiB)|0|4096|4096|0|
|CHR 1 (4 KiB)|0|4096|4096|0|
|CHR 2 (4 KiB)|0|4096|4096|0|
|CHR 3 (4 KiB)|0|4096|4096|0|
|CHR 4 (4 KiB)|0|4096|4096|0|
|CHR 5 (4 KiB)|0|4096|4096|0|
|CHR 6 (4 KiB)|0|4096|4096|0|
|CHR 7 (4 KiB)|0|4096|4096|0|
|CHR 8 (4 KiB)|0|4096|4096|0|
|CHR 9 (4 KiB)|0|4096|4096|0|
|CHR 10 (4 KiB)|0|4096|4096|0|
|CHR 11 (4 KiB)|0|4096|4096|0|
|CHR 12 (4 KiB)|0|4096|4096|0|
|CHR 13 (4 KiB)|0|4096|4096|0|
|CHR 14 (4 KiB)|0|4096|4096|0|
|CHR 15 (4 KiB)|0|4096|4096|0|
|CHR 16 (4 KiB)|0|4096|4096|0|
|CHR 17 (4 KiB)|0|4096|4096|0|
|CHR 18 (4 KiB)|0|4096|4096|0|
|CHR 19 (4 KiB)|0|4096|4096|0|
|CHR 20 (4 KiB)|0|4096|4096|0|
|CHR 21 (4 KiB)|0|4096|4096|0|
|CHR 22 (4 KiB)|0|4096|4096|0|
|CHR 23 (4 KiB)|0|4096|4096|0|
|CHR 24 (4 KiB)|0|4096|4096|0|
|CHR 25 (4 KiB)|0|4096|4096|0|
|CHR 26 (4 KiB)|0|4096|4096|0|
|CHR 27 (4 KiB)|0|4096|4096|0|
|CHR 28 (4 KiB)|0|4096|4096|0|
|CHR 29 (4 KiB)|0|4096|4096|0|
|CHR 30 (4 KiB)|0|4096|4096|0|
|CHR 31 (4 KiB)|0|4096|4096|0|

Unknown file offsets $01D2A, $01D2B, $03229, $0322A, $0322B, $1402B, $1402C, $1402D, $14380, $14395, $14503.
