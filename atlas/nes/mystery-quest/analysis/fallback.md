# Round 2 disassembly handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized a structural proof exception only for the verified physical complement `[[15087,1]]`, capped at 10 bytes. Before annotation the loaded state, current export and [pass-001](../maps/pass-001.json) were identical. Physical interval subtraction over all 65,552 bytes and analysis.unknown agreed on this single gap. The input hash matched workspace.json.

At file [15087,15088), hex [$3AEF,$3AF0), CNROM PRG1 CPU $BADF with fixed slots [0,1,2,3], the isolated $60 could be an RTS or a literal. Four dispatcher words precede it. A fifth would overlap the fetched INC at $BAE0. The [r1-column rejection](redirect/r1-column/review.md) stands. No ready leads, new research or replay. Meaning and reachability remain unknown.

map.annotate added only ID 532, unlabeled generic Data with Manual provenance and confidence 0.0. All 531 previous regions compare equal. Of 65,552 classified bytes, 65,551 retain prior structural support and one uses the exception. Code remains 17,096 bytes. Non-code including fallback totals 48,456. Header 16/0, PRG0–3 and CHR0–3 each 8192/0 classified/unknown. Natural fetched starts remain 3,326.

map.validate passed before and after. analysis.unknown returned zero gaps after. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match byte for byte. Map SHA-256 8bc99db93361b5bae632bb8c846809816635f091d4a764e0ce1bdbe8d6f8f7ec. [Checkpoint verification](pass-002-verification.json) confirms a byte-identical [rebuild](../generated/pass-002/game.asm) with input SHA-256 36dc0c95e7330728476d4a5b41bce76d813e3293e4612fcbb19c0ae3136a6968. [No toolkit issues found](toolkit-issues.md). Commentary review of pass-002 remains separate.

## Final disposition

[Commentary acceptance](../commentary/progress.md) and [strict audit](../commentary/audit.json) passed. The [lead history](leads.json) closes round 2 without any new or revised leads. The exception records a mapping decision only. The original code-versus-data question remains open.

|Physical bank|Code|Other including images and text|Unknown|Manual subset of other|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|6144|2048|0|0|
|PRG1|6968|1224|0|1|
|PRG2|3351|4841|0|0|
|PRG3|633|7559|0|0|
|CHR0 through CHR3, each|0|8192|0|0|
