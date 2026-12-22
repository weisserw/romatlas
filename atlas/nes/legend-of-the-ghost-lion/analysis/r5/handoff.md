## Round 5 disassembly handoff, pass-005

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the user's explicit exception for the exact five remaining bytes. Independent structural evidence still covers 262155 bytes (31612 code and 230543 data including header, text and CHR). Five bytes remain structurally ambiguous. Total mapped data is 230548. All 945 prior regions are unchanged. The user authorized generic Data of unknown meaning on these four ranges only. Manual provenance and confidence 0.0 record the exception without claiming structural proof or execution.

|ID|Physical offset decimal|Length|Inclusive hex|8 KiB PRG|Unresolved alternatives|
|---|---:|---:|---|---:|---|
|946|16378|2|03FFA–03FFB|1|LDY #$1F or two literals before reset fragment|
|947|44449|1|0ADA1|5|RTS or spare byte after area-change terminator|
|948|115118|1|1C1AE|14|RTS or spacer between test exit and selected no-op|
|949|128796|1|1F71C|15|RTI or spare byte between NMI enable and frame wait|

[Pass-004 totals](../r4/totals.md) still give evidence-backed bank counts. Each PRG and CHR bank now maps 8192 classified and zero unknown bytes, with 16 classified and zero unknown header bytes. The prior unknown column gives the Manual count per bank. [Rejection review](../redirect/r4/handoff.md) and [scenarios](../scenarios.json) stand. All eleven leads remain verified. No new experiments or reachability claims. Reopen only on new distinguishing evidence.

[Guarded edits](apply.py) checked the input hash and exact complement before map.annotate. Store validation, save, export, checkpoint validation and [byte-identical rebuild](../pass-005-verification.json) passed. State, current map and pass-005 SHA256 cc0670d28743ff8c623c7269b7146dd9e8c5ac2b639aa46e70d69d1bf6e7f2e0. Commentary should refresh all four former gaps and preserve uncertainty. 22 GiB free, scratch 500 KiB. [Toolkit](../toolkit-issues.md) — no toolkit issues found.
