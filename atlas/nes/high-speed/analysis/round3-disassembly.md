# High Speed — round 3 disassembly

### Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Completion uses the user's explicit exception. Evidence supports 196,618 bytes, comprising 49,365 code and 147,253 non-code. The other six bring mapped non-code to 147,259 by manual decision only. Their meaning and code-versus-data status remain unresolved.

Independent union of non-Unknown physical ranges in the restored [pass-002 map](../maps/pass-002.json) left exactly the authorized decimal offset and length pairs [[3444,2],[8467,1],[23786,1],[25399,1],[103226,1]]. File offsets include the 16-byte header. The [exit review](redirect/r2-exits/results.md) remains applicable.

| File bytes inclusive | PRG bank | Region ID | Unresolved interpretation |
|---|---:|---:|---|
| $0D74–$0D75 | 0 | 1261 | No independent stack contract establishes a pull and return. |
| $2113 | 1 | 1262 | A return after a jump or residual data could precede the table. |
| $5CEA | 2 | 1263 | The jump and following table leave the possible return ambiguous. |
| $6337 | 3 | 1264 | No independent exit distinguishes a return from leftover data. |
| $1933A | 12 | 1265 | The eight-value lookup stops short of the possible return before the next routine. |

Only these gaps received map.annotate with kind Data, provenance Manual, confidence zero, unknown meaning and no labels or execution views. All 1,260 previous region records compared equal. The 1,265 current records cover the image once. No new execution, research or [lead](leads.json) changes. Prior windows still cover 6,373 instruction starts, including 4,071 natural and 2,302 additional assisted starts.

| Physical bank | Code | Supported non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 0 | 5940 | 2250 | 2 | 8192 | 0 |
| PRG 1 | 6764 | 1427 | 1 | 8192 | 0 |
| PRG 2 | 5314 | 2877 | 1 | 8192 | 0 |
| PRG 3 | 5022 | 3169 | 1 | 8192 | 0 |
| PRG 4 | 3737 | 4455 | 0 | 8192 | 0 |
| PRG 5 | 3924 | 4268 | 0 | 8192 | 0 |
| PRG 6 | 2451 | 5741 | 0 | 8192 | 0 |
| PRG 7 | 1135 | 7057 | 0 | 8192 | 0 |
| PRG 8 | 2156 | 6036 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 12 | 1353 | 6838 | 1 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 14 | 4752 | 3440 | 0 | 8192 | 0 |
| PRG 15 | 6817 | 1375 | 0 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 | 8192 | 0 |

The configured toolkit validated the restored and updated stores. Saved state and [current export](../maps/current.json) match the validated [pass-003 map](../maps/pass-003.json) exactly. Map SHA-256 is `4879e857bb5c1209c01529fbd8191cd40d55fedf6c9a2afb78db83e519323bc6`. The [new source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Original ROM SHA-256 remains `44ec71adcbde58f552618e04084c35060e34969ec17c7d7efd8de3eb2e981a9b`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off to commentary for current-source review.
