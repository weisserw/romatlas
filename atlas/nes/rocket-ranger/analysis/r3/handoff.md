# Rocket Ranger • disassembly handoff

### Round 3 disassembly • pass-003 • complete under batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly waived structural proof for the exact final four bytes in this batch. Before map.annotate, the union of non-Unknown physical regions left exactly `[[153235,1],[164062,1],[191744,1],[246192,1]]` as decimal [offset,length] pairs including the iNES header, four bytes within the ten-byte cap. The saved state and current export matched pass-002. All four bytes are $60. Each could be a spare RTS or a non-code separator or trailer. Their meaning and code-versus-data status remain unresolved. IDs 922–925 use generic Data with Manual provenance, confidence 0, no label or execution view. No prior annotation changed.

|Lead|ID|File offset|CPU alias|Effective PRG banks|Reason ambiguity persists|
|---|---:|---|---|---|---|
|R1-airship|922|$25693|$9683|18 19 30 31|Both signed axes end before it.|
|R1-box|923|$280DE|$80CE|20 21 30 31|The win path already returns.|
|R1-boss|924|$2ED00|$ACF0|22 23 30 31|One path jumps away and the other skips it.|
|R1-loss|925|$3C1B0|$C1A0|variable variable 30 31|The timer exits early and the flash loop jumps away.|

Evidence-backed classification remains 262,156 bytes, comprising 25,343 code and 236,813 non-code. The other four count only by user authorization. All 925 regions have evidence fields. The [prior review](../redirect/r2-exits/review.md) and [lead history](../leads.json) stand. No new control or consumer evidence, gameplay, or reachability claims. [Execution coverage](../scenarios.json) remains 4,022 instruction starts and 8,431 bytes, 4,637 only with edits. [Toolkit issues](../toolkit-issues.md) unchanged, NES-001 nonblocking, no new findings.

Internal validation passed before and after annotation. Saved state and exported map both passed stock validation and match [pass-003](../../maps/pass-003.json), SHA-256 `3e0f919e3da21bf29d1ed7377f66c0a83794310f752df62871edcc6e526d4db5`. [Generated rebuild](../pass-003-verification.json) byte-identical to the unchanged input. Commentary and editorial review must use this checkpoint.

|Physical 8 KiB PRG|Code|Supported non-code|Manual exception|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|0|8192|0|8192|0|
|5|0|8192|0|8192|0|
|6|0|8192|0|8192|0|
|7|0|8192|0|8192|0|
|8|0|8192|0|8192|0|
|9|0|8192|0|8192|0|
|10|0|8192|0|8192|0|
|11|0|8192|0|8192|0|
|12|912|7280|0|8192|0|
|13|0|8192|0|8192|0|
|14|0|8192|0|8192|0|
|15|0|8192|0|8192|0|
|16|3094|5098|0|8192|0|
|17|0|8192|0|8192|0|
|18|4708|3483|1|8192|0|
|19|1796|6396|0|8192|0|
|20|1531|6660|1|8192|0|
|21|0|8192|0|8192|0|
|22|0|8192|0|8192|0|
|23|1929|6262|1|8192|0|
|24|0|8192|0|8192|0|
|25|0|8192|0|8192|0|
|26|0|8192|0|8192|0|
|27|0|8192|0|8192|0|
|28|0|8192|0|8192|0|
|29|0|8192|0|8192|0|
|30|6750|1441|1|8192|0|
|31|4623|3569|0|8192|0|
