# Manual fallback for the final six bytes

## Round 3 · disassembly handoff · pass-003

The user explicitly authorized a single batch of generic Manual Data for the exact pass-002 complement if at most ten bytes remained. Before annotation, the disjoint physical coverage check found exactly six bytes across four half-open ranges.

| ID | File range | Offset | Length | PRG bank |
|---|---|---:|---:|---:|
| 1023 | [$03E20,$03E22) | 15904 | 2 | 1 |
| 1024 | [$03E48,$03E4A) | 15944 | 2 | 1 |
| 1025 | [$0CAFD,$0CAFE) | 51965 | 1 | 6 |
| 1026 | [$1CAFD,$1CAFE) | 117501 | 1 | 14 |

The [prior review](redirect/r2-delta/review.md) could not distinguish independent empty returns from separators after existing returns. Their meaning remains unknown. The four unlabeled map.annotate entries have confidence 0 and no execution views. The map now covers all bytes by user convention. Structural evidence still covers 262,154 bytes, with six manual exceptions. No further research or execution. Sampled execution remains 8,803 bytes, including 7,634 natural. [R1-01](leads.json) remains verified with no new leads.

All 1,022 prior records match [pass-002](../maps/pass-002.json) by ID. Internal and exported validation passed. Saved state, current export and [pass-003](../maps/pass-003.json) share SHA256 `c94f6f328120c0d859f66dcf0e2da94b096af3399ece4a931d518dac9b1e16a5`. The [checkpoint rebuild](pass-003-verification.json) matched all 262,160 original bytes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
