# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

### Pass 001 classification and verification

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Incomplete. All 103 regions have static evidence and 12042 code bytes have explicit fixed CNROM views. Other classified bytes total 53508. Commentary remains separate.

| Physical 8 KiB bank | Code | Data incl. image/fill | Unknown |
|---|---:|---:|---:|
| iNES header |0|16|0|
| PRG 0 |6911|1281|0|
| PRG 1 |5131|3059|2|
| PRG 2 |0|8192|0|
| PRG 3 |0|8192|0|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| CHR 2 |0|8192|0|
| CHR 3 |0|8192|0|

No incoming leads. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both verified byte-identical, with map validation, save and export successful. [Checkpoint map](../maps/pass-001.json) SHA-256 3a5c23766dc503da2472d27dbb4f972a57a8e76e9adaf1e9b4ad19fd3c89ed6c. [Generated source](../generated/pass-001/game.asm). No toolkit blockers, [no toolkit issues found](toolkit-issues.md).

[Scenarios](scenarios.json) cover controller menus and artificial progression through all normal stages, Party, rankings and three medal endings. Saved two-frame windows cover 989 unique PRG opcode starts (2080 bytes including operands), 340 starts on unedited branches. Zero aggregate drops, zero detail capacity intentionally discards individual events. Earlier 120-frame startup probe timed out at 48 completed frames with 1121 aggregate starts, excluded from saved totals. Untraced fresh replay reproduced F663. Single late Start attempt failed to advance, use full route. See [gameplay](gameplay.md).

[Static check](pass-001/check.py) compared discovery from 150 unique roots with [independent flow](pass-001/flow.py) respecting inline data. Before annotations 5462 candidates, 3527 references, only indirect diagnostic $A3F4. Accepted 5442 matching instruction boundaries (11989 bytes), excluding speculative fallthrough after JSR $A3E0. Dispatcher consumes both return bytes and indexes adjacent words. All four contiguous lists end at independently coherent code with aligned, stack-compatible handlers. Six additional static entries at $8C57, $9E6A, $A3AE, $B22D, $B4A4, $B4D0 add 53 bytes by neighboring contracts detailed in [annotations](pass-001/classify.py). No assertion of actual callers. Indexed constants, sound directory/streams, pointer-backed tile scripts, sprite records, palettes, CHR and fill accounted separately. Mixed data checked for references, repeated layouts and flow conflicts. Detailed internal organization remains open.

Only file $25BA (CPU $A5AA) and $348F ($B47F), both in PRG 1, remain unknown. $A5A7 jumps over the first to $A5AB. The second sits between the return at $B47E and $B480 helper. Both are isolated $60 bytes. No accepted edge or coverage, no address words except $A5AA across opcode boundaries at $9E9D and $9F46. RTS decoding alone is insufficient. Redirect can compare independent no-op handler or redundant epilogue conventions against isolated data or fill. Further gameplay has low expected value given the closed dispatch graph. No terminal exhaustion claim.

### Round 1 redirect handoff, r01-exits

[Plan](redirect/r01-exits/plan.md), [comparison and exact state complement](redirect/r01-exits/results.txt), [rejection review](redirect/r01-exits/review.md), [empty lead pass](leads.json). No proposals or accepted changes. Pass-001 totals and verification above unchanged. Compared adjacent exits, all inline selector offsets including wrap, stack and data readers. No independent exit slot or non-code pattern established. Incomplete at file $25BA ($A5AA) and $348F ($B47F), one byte each, fixed bank 1. Prior broad progression sufficient for these questions. No actionable continuation identified. No toolkit issues found, see [report](toolkit-issues.md).

### Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Verified the entire pass-001 physical complement `[[9658,1],[13455,1]]`. User authorized generic Data with Manual provenance for these two bytes only. Fixed PRG 1 file $25BA (CPU $A5AA) is skipped by the jump to $A5AB. File $348F (CPU $B47F) separates a return and the next helper. [r01-exits](redirect/r01-exits/review.md) established neither a separate entry nor a reader. Both meanings remain unknown, and either could be an orphan RTS. Confidence 0.5 records unresolved code versus data. Classification is complete under this exception. All 103 Static regions are unchanged, with 2 Manual additions via map.annotate and notes on all 105 regions.

| Physical bank | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |6911|1281|0|
| PRG 1 |5131|3061|0|
| PRG 2 and 3, each |0|8192|0|
| CHR 0 through 3, each |0|8192|0|
| Total |12042|53510|0|

No leads, research or gameplay this pass. [Saved execution](scenarios.json) remains 989 opcode starts and 2080 bytes including operands. Internal and portable validation passed. Saved state, current export and [checkpoint map](../maps/pass-002.json) share SHA-256 `30fc7ebd18e96d3ff34d5b7dc681b67197be559ea602e5133fcbc21aec1ac031`. [Verification](pass-002-verification.json) confirms [generated assembly](../generated/pass-002/game.asm) rebuilt byte-identically against unchanged input. [no toolkit issues found](toolkit-issues.md). Next phase should preserve both caveats when reviewing current commentary.
