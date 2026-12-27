## Round 4 · disassembly · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map count includes the user's batch exception for exactly [[121596,2]] (physical offset and length), file $1DAFC–$1DAFD in fixed PRG 14, CPU $DAEC–$DAED with slots [null,null,14,15]. The evidence-backed count remains 131086. Independent checks confirmed this was the only gap in pass-003 and within the ten-byte limit. Manual generic Data region 734 has unknown meaning, no label and zero structural confidence. No new proof or reachability claim. R1-display remains unresolved. The [prior review](../redirect/r3-review/handoff.md) found that EA EA between RTS and the $DAEE entry could encode a short delay or spacing. All earlier regions and [lead outcomes](../leads.json) stand. Reused [scenarios](../scenarios.json), including the artificial ending, with 13,003 observed code bytes and 8,614 from unedited routes. No new research or execution.

[Procedure](apply.py) loaded and validated the saved map, used map.annotate and validated again before save and export. [State](../state.json), [current export](../../maps/current.json) and [checkpoint](../../maps/pass-004.json) agree. [Generated source](../../generated/pass-004/game.asm) [rebuilt byte-identically](../pass-004-verification.json). 21,458 Code, 65,124 Data including the header and exception, 42,608 Image and 1,898 Padding. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Next phase is commentary on pass-004.

|Physical bank|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|619|7573|0|
|2|0|8192|0|
|3|731|7461|0|
|4|0|8192|0|
|5|1349|6843|0|
|6|0|8192|0|
|7|3017|5175|0|
|8|0|8192|0|
|9|728|7464|0|
|10|0|8192|0|
|11|263|7929|0|
|12|0|8192|0|
|13|642|7550|0|
|14|8148|44|0|
|15|5961|2231|0|
