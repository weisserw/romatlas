# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

21458 code and 109628 data bytes in 559 regions with evidence throughout. 5797 unique ROM instruction starts observed covering 12756 bytes (8614 bytes in unedited runs). Frame sampling, no aggregate losses. Detail capacity zero by design.

Baseline and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal map validated before save/export. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json), [analysis](d1/notes.md). Empty lead queue, no IDs to disposition. Only unresolved bytes are file $1DAFC–$1DAFD, CPU $DAEC–$DAED, PRG 14. Review potential timing entry versus alignment in redirect. No toolkit issues found in [report](toolkit-issues.md). Commentary and editorial review pending.

## Round 1 redirect · pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Handoff](redirect/r1-display/handoff.md) and [exact complement/rejection review](redirect/r1-display/ledger.md). Per-bank classification and verification unchanged. R1-display blocked on $1DAFC–$1DAFD despite stack-path, timing and placement checks. [R1-streams and R1-parts](leads.json) ready for independent review of 5,750 already classified bytes across course, parts and ending blocks. No map edits or new unknown coverage. [Artificial progression](scenarios.json) includes active samples on pages 1/2/4 and music-completion shortcuts from ending tally through GAME OVER to title. 5,906 observed starts covering 13,003 instruction bytes in total, 8,614 bytes unedited. No toolkit issues found in [report](toolkit-issues.md). Next phase disassembly.

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

All 613 regions have evidence. 21,458 code bytes and 109,628 data bytes. 5,906 observed instruction starts cover 13,003 bytes, including 8,614 in unedited scenarios.

[Handoff](d2/handoff.md) and [bounds](d2/bounds.txt). Verified R1-streams (12 music channels and all six connected course streams) and R1-parts (image transfers, pointers and layout). [Scenarios](scenarios.json) reused through ending and title return. Added artificial provenance for 247 bytes from eight redirect captures. R1-display still blocked at PRG 14 $DAEC–$DAED, file $1DAFC–$1DAFD. No new timing or alignment evidence.

Internal map validated and saved, export identical to [pass-002](../maps/pass-002.json). [Source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Prior commentary preserved for full current-source review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

All 697 regions have evidence. 21,458 code and 109,628 data bytes. Execution unchanged at 5,906 observed starts covering 13,003 bytes including 8,614 in unedited runs. Reused [progression](scenarios.json) through artificial ending and title return.

[Handoff](d3/handoff.md) and [bounds](d3/bounds.txt). Verified R2-screen and R2-audio plus connected directories, refining 18,125 already classified bytes. R1-display remains blocked at PRG 14 CPU $DAEC–$DAED, file $1DAFC–$1DAFD. Neither delay nor spacing distinguished by these new data references.

Validated and saved internal state equals [pass-003](../maps/pass-003.json) and current export. [Source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Full current commentary next. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal review · pass-003

[Round 3 review](redirect/r3-review/handoff.md) and [coordinator decision](progress.md) retain only the two unknown bytes at $1DAFC–$1DAFD. No ready leads remain. The [editorial review](../commentary/editorial-audit.md) incorporated the confirmed HUD findings. SlotSpeedGroup clarifies the already delimited first 15 bytes of RaceDisplayTables in source. The indexed constants and remaining records fit the existing Data classification. No changed transfer, control path or unknown boundary follows.

## Round 4 · disassembly · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map count includes the user's batch exception for exactly [[121596,2]] (physical offset and length), file $1DAFC–$1DAFD in fixed PRG 14, CPU $DAEC–$DAED with slots [null,null,14,15]. The evidence-backed count remains 131086. Independent checks confirmed this was the only gap in pass-003 and within the ten-byte limit. Manual generic Data region 734 has unknown meaning, no label and zero structural confidence. No new proof or reachability claim. R1-display remains unresolved. The [prior review](redirect/r3-review/handoff.md) found that EA EA between RTS and the $DAEE entry could encode a short delay or spacing. All earlier regions and [lead outcomes](leads.json) stand. Reused [scenarios](scenarios.json), including the artificial ending, with 13,003 observed code bytes and 8,614 from unedited routes. No new research or execution.

[Procedure](d4/apply.py) loaded and validated the saved map, used map.annotate and validated again before save and export. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-004.json) agree. [Generated source](../generated/pass-004/game.asm) [rebuilt byte-identically](pass-004-verification.json). 21,458 Code, 65,124 Data including the header and exception, 42,608 Image and 1,898 Padding. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next phase is commentary on pass-004.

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
