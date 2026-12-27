## Round 3 — pass-004 manual fallback

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

This counts the explicit user exception. Evidence-backed classification remains 196616 / 196624 (99.99593%), comprising 33,750 code (12,626 Observed including edited routes) and 162,866 non-code. Manual generic Data adds 8 bytes with unknown meaning, making 162,874 mapped non-code bytes including placeholders. No new execution or structural proof.

The user authorized only the exact pass-003 complement within a ten-byte cap. Rechecked decimal file offset and length pairs [[16,1],[8589,1],[15851,1],[16399,1],[53023,1],[100732,1],[122895,2]]. Four isolated $60 bytes remain ambiguous. In [14,0,1,15], file $1E00F + $10 encode LDX #$00 and $400F + $1E010 encode BNE $E005. NES-02 blocks split Code views. [R2 findings](redirect/r2/review.md) stand. [Leads](leads.json) R1-flow, R1-local, R1-grids, R1-tail verified, R1-hold still blocked on evidence or representation, no ready leads. [Toolkit issues](toolkit-issues.md) NES-01 buttons array workaround and NES-02 unchanged.

All PRG banks 0–15 now 8192 mapped / 0 unknown each. Manual counts are 1 in banks 0, 6, 12, 14 and 15 and 3 in bank 1. File $400F is the last byte of bank 1 after accounting for the header. Other PRG banks, header (16/0) and CHR banks 0–7 (8192/0 each) unchanged. All earlier region records preserved. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) match. map.validate passed and [rebuild](pass-004-verification.json) is byte-identical. 22G free, 4K scratch.

### Physical storage record

Offsets include the 16-byte header. The original [pass-003 map](../maps/pass-003.json) SHA-256 was 6b5851c50422817202872492cffc86bf2920794c06e69a0825991767c722848e. map.annotate added seven unlabeled Manual Data regions at confidence zero. IDs 1012–1018 follow the order below.

|File hex inclusive|PRG bank|Bytes hex|Unresolved role or split instruction|
|---|---|---|---|
|10|0|00|$A000 immediate for $9FFF LDX|
|218D|1|60|$C17D before response vectors|
|3DEB|1|60|$DDDB after sprite records|
|400F|1|D0|$DFFF BNE opcode|
|CF1F|6|60|$AF0F between award return and guidance|
|1897C|12|60|$A96C after eight anchor entries|
|1E00F–1E010|14 then 15|A2 04|$9FFF LDX opcode and unrelated $E000 branch displacement|

The four isolated values could be RTS stubs, residue or data. Prior checks of vectors, stack behavior, indexed consumers and nearby layouts did not resolve them. The adjacent A2 and 04 are parts of different CPU instructions. The manual convention conveys no new structural or reachability finding. No gameplay or additional research was performed.

### Checkpoint coverage by physical 8 KiB bank

Observed counts include edited routes. The totals use file intersections with bank boundaries starting at offset 16.

|Physical area|Code|Observed within code|Evidence-backed non-code|Manual Data|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|0|16|0|0|
|PRG 0|5319|1342|2872|1|0|
|PRG 1|3449|1078|4740|3|0|
|PRG 2|1049|398|7143|0|0|
|PRG 3|1609|629|6583|0|0|
|PRG 4|275|109|7917|0|0|
|PRG 5|2124|174|6068|0|0|
|PRG 6|2823|1408|5368|1|0|
|PRG 7|589|367|7603|0|0|
|PRG 8|396|116|7796|0|0|
|PRG 9|72|0|8120|0|0|
|PRG 10|429|186|7763|0|0|
|PRG 11|0|0|8192|0|0|
|PRG 12|1537|866|6654|1|0|
|PRG 13|895|598|7297|0|0|
|PRG 14|6932|3370|1259|1|0|
|PRG 15|6252|1985|1939|1|0|
|CHR 0|0|0|8192|0|0|
|CHR 1|0|0|8192|0|0|
|CHR 2|0|0|8192|0|0|
|CHR 3|0|0|8192|0|0|
|CHR 4|0|0|8192|0|0|
|CHR 5|0|0|8192|0|0|
|CHR 6|0|0|8192|0|0|
|CHR 7|0|0|8192|0|0|
