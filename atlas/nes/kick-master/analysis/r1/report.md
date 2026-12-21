ROM classification: 90.30% (236741 / 262160 bytes classified; 25419 bytes unknown).

Incomplete. 37598 code (12117 observed instruction bytes across 5946 distinct sampled file starts, 9103 trace keys separating artificial from natural, artificial and natural combined), 199143 non-code. Evidence on all 1064 regions. Static confidence .97, observed 1.0. Full source commentary pending. [Exact unknown file offsets, hex end exclusive](r1/unknown.txt).

|Storage|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1744|6401|47|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|2587|1|5604|
|PRG 8|3654|1|4537|
|PRG 9|3073|1|5118|
|PRG 10|6491|271|1430|
|PRG 11|6818|673|701|
|PRG 12|662|1|7529|
|PRG 13|669|7517|6|
|PRG 14|4983|2927|282|
|PRG 15|6917|1110|165|
|CHR block 0|0|8192|0|
|CHR block 1|0|8192|0|
|CHR block 2|0|8192|0|
|CHR block 3|0|8192|0|
|CHR block 4|0|8192|0|
|CHR block 5|0|8192|0|
|CHR block 6|0|8192|0|
|CHR block 7|0|8192|0|
|CHR block 8|0|8192|0|
|CHR block 9|0|8192|0|
|CHR block 10|0|8192|0|
|CHR block 11|0|8192|0|
|CHR block 12|0|8192|0|
|CHR block 13|0|8192|0|
|CHR block 14|0|8192|0|
|CHR block 15|0|8192|0|

No prior leads. [Scenarios and sample gains](scenarios.json) include natural forest play and menu branches plus artificial room visits and ending. [Evidence and next work](investigation.md). Baseline and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate OK, map.save state.json and map.export ../maps/current.json. Checkpoint map SHA256 81fc81f1abca130149d663eb828c4febf04949b70623f81ed02556e54949d5e9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
