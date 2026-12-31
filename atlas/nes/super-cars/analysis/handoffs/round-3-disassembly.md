# Round 3 disassembly · pass-003 · complete under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Of 670 regions, 669 retain their original evidence for 131086 bytes (25055 code and 106031 non-code including the header). The other 2 bytes are a user-authorized batch fallback. Mapped non-code totals 106033 bytes including this exception. No new execution evidence. [Prior scenarios](../scenarios.json) sampled 9766 instruction bytes, 9200 during ordinary play.

The internal pass-002 state matched the checkpoint and current export. Independent physical byte coverage across the whole image left exactly decimal `[[130448,2]]`, within the 10-byte cap. The user waived structural proof solely for that range, file $1FD90–91, fixed bank 15 at CPU $FD80–81 with slots [*,*,14,15]. Added region 670 via `map.annotate` as unlabeled generic Data, Manual provenance, confidence 0.0, meaning unknown. All earlier annotations remain unchanged.

[R1-PREFIX](../redirect/r2-prefix/review.md) remains structurally ambiguous. Two jumps target $FD80 but the stored instruction overlaps the setup store and reaches BRK without an established handler. No independent data format was found. The [blocked hypothesis](../leads.json) stays on record. The administrative fallback makes no execution or reachability claim. No investigation or gameplay repeated.

| PRG 8 KiB | Code | Supported non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| 0 | 4392 | 3800 | 0 | 8192 | 0 |
| 1 | 516 | 7676 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 864 | 7328 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 2518 | 5674 | 0 | 8192 | 0 |
| 11 | 1060 | 7132 | 0 | 8192 | 0 |
| 12 | 3492 | 4700 | 0 | 8192 | 0 |
| 13 | 549 | 7643 | 0 | 8192 | 0 |
| 14 | 5993 | 2199 | 0 | 8192 | 0 |
| 15 | 5671 | 2519 | 2 | 8192 | 0 |

Internal validation passed before and after annotation. Saved state and portable export match [pass-003](../../maps/pass-003.json), SHA-256 `043d8aa4cd1e3826fe07953d0bb30eb52fa8afd36480bc05b372e279c5545b6d`. Checkpoint map validation passed and [verification](../pass-003-verification.json) confirmed a byte-identical rebuild. [NES-01](../toolkit-issues.md) remains nonblocking. No new findings. Hand off to commentary to reconcile the new region and retain its uncertainty.
