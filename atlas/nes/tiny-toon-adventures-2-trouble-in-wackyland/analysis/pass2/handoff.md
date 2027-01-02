## Round 2 disassembly — pass-002, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides four unresolved bytes. 58,589 Code and 203,567 Data including 131,072 Image. All 1,717 regions have evidence, 45 labeled. Kept all 1,711 pass-001 records unchanged. Added IDs 1712–1717 with Static provenance only. No new observations. Existing 8,583 sampled starts cover 18,779 code bytes including artificial routes, leaving 39,810 code bytes statically inferred without samples. Reviewed all 22 prior scenarios. Ordinary play through the coaster plus artificial later rides, castle, boss, finale and credits already cover the representative milestones. The ineffective early input attempts were superseded. No outstanding late shortcut. Replaying them or forcing a stub would not establish structural intent. No new inputs or edits.

[Verification](../pass-002-verification.json) passed after map.load, map.annotate, map.validate, map.save, map.export and python3 run.py checkpoint pass-002. [State](../state.json), [current](../../maps/current.json) and [checkpoint](../../maps/pass-002.json) SHA-256 42d12478a5cbf270d784a7f9bb16c19185e27e881ed1c7771ef6dbc1b2cd9c65. [Source](../../generated/pass-002/game.asm) d5097389f56ff499b727a3b88d342fb923a9a121eadb32ec72f26d00889956c3 rebuilt byte-identically against 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319. Disk 19 GiB free, no scratch. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

### Verification decisions

[Leads](../leads.json), [prior contracts](../redirect/r01-contracts/handoff.md), [bank-aware checks](review.py), [results](results.txt), [annotations](decisions.json) and [routes](../scenarios.json). Source lines refer to the unchanged pass-001 reading copy 8fc2abfaa95eedc585f47978d06b738ca8a71b0d06d1ae78c701d3dcab3abbbd. Half-open physical spans include header. Effective MMC3 banks in slot order, * unconstrained. Independently inspected adjacent code and each proposed downstream path. All destinations already mapped. No new inline-table crossings, selectors or inferred live callers. All six verified structurally, no retry unless contradictory entry or data evidence emerges.

- R1-Vertical [00F9F,00FA2) 0/1/14/15 $8F8F. Lines 3010–3122. Opposite helper skip, exact borrow and commit verified for A=$10 from $01/$08 to $00/$E8 and $01/$28 to $01/$18. The nested call returns to the common stores.
- R1-Raft [1319C,1319D) 8/9/14/15 $B18C. Lines 17118–17435. Class minus one selects slots 2 and 4 for steep slopes. Opposed sign branches and pushes, same sound and stop, reversed sprite stores and signed tilt across 37 bytes ending at the same jump predict the parallel $B0F1 return before the next dispatch target. Both handlers can branch to $B0F1. The later return has no proven edge.
- R1-Duel [179A3,179A6) 10/11/14/15 $B993. Lines 27459–27925. The pair of jumps selects either update plus display or only display. $BACE and $BB32 repeat the latter. $CC35 consumes its own return, leaving the action stack balanced. Volley independently bounds the tail.
- R1-Probe [17EB7,17EBA) 10/11/14/15 $BEA7. Lines 20240–20285, 26091–26134 and 28378–28525. For classes 0,1,3 the adjacent slope routine gives 1,$0F,$0F. For 5/6 it gives $0F when unarmed or 1 on retention or redirection. Class $0F survives CMP #5. All six cases clear Z. The zero-result stub separately matches the immediate return at $BEC9, the adjacent load/return boundary and zero-sensitive sampling interface. No connection asserted to the rebound BEQ. Lower confidence because three-byte literal tables occur locally, though the nearby particle index cannot reach here.
- R1-Voice [18994,18998) 12/13/14/15 $8984. Lines 28770–28791, 28887–28895 and 30156–30335. Y goes from $FF to 0 on first command and survives dispatch. Twenty corresponding fetch sites, with duration and tuning storing A before a separate cursor advance, support an argument reader returning at Y+1 with X intact. No direct dispatch claim.
- R1-Mode [1F727,1F72A) */*/14/15 $F717. Lines 37517–37855. Same target as $F773 and $F78C. Under the opening stack, $F838 advances 0 to 1 step 0, allowing setup to choose 5 and exit to 0. Timeout chooses 7, Start via blink chooses 8. Neither establishes this entry.

### Remaining intervals and next review

Retained four blocked leads after checking the primary boundaries against the [prior rejection review](../redirect/r01-contracts/handoff.md). Each physical span contains one $60. No discriminating code or generic non-code pattern locally.

- R1-Drop [14C8A,14C8B) 10/11/14/15 $8C7A. Three inline words end here and $8C7B starts DEC. No default stacked return or fourth whole word.
- R1-AudioReturn [18080,18081) 12/13/14/15 $8070. Both command words choose the preceding RTS. $8071 starts pause handling.
- R1-VelocityReturn [1ED56,1ED57) */*/14/15 $ED46. Subtraction already returns before this byte, addition starts with CLC after it.
- R1-ResetReturn [1FDE2,1FDE3) */*/14/15 $FDD2. Mapper helper already returns, reset at $FDD3 lacks a caller stack.

New comparison for redirect to consider after full commentary. Among pass-001 data regions of at most three bytes immediately enclosed by Code, all five are referenced triples. No isolated one-byte literal analogue there. This sample is selected by prior classifications, so absence alone cannot resolve the three adjacent-return cases. Compare both neighbors of independently targeted RTS pairs and actual one-byte data or alignment practices before relying on a shared convention. The drop follows a table and needs separate consideration. Avoid repeating isolated opcode scans. Full current-source review and editorial acceptance pending. Prior commentary and reading copy unchanged.

|PRG bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|00|5825|2367|8192|0|
|01|0|8192|8192|0|
|02|3510|4682|8192|0|
|03|1049|7143|8192|0|
|04|0|8192|8192|0|
|05|0|8192|8192|0|
|06|5377|2815|8192|0|
|07|0|8192|8192|0|
|08|6424|1768|8192|0|
|09|7323|869|8192|0|
|10|7514|677|8191|1|
|11|6049|2143|8192|0|
|12|3376|4815|8191|1|
|13|0|8192|8192|0|
|14|4991|3201|8192|0|
|15|7151|1039|8190|2|

Header 16 Data. CHR banks 0–15 each 8192 Image. All classified, zero unknown. Per-bank sampled lengths remain as in pass-001.
