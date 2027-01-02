# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown).

58,572 Code and 203,567 Data including 131,072 Image. All 1,711 internal regions have evidence, 39 have labels. Editorial coverage pending. Sampled instruction starts 8,583 covering 18,779 code bytes, with 39,793 further statically inferred code bytes. Only explicit fetches count, including artificial routes. [scenarios](scenarios.json) records which were edited, gains in first-seen order and replay details. The first appearance determines provenance notes where the same PC appears on multiple routes. See [gameplay](gameplay.md). No incoming leads in leads.json. No toolkit issues found, see [report](toolkit-issues.md).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both validated and rebuilt byte-identically against 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319. Internal map.validate passed before map.save and map.export. [Current](../maps/current.json) and [checkpoint](../maps/pass-001.json) SHA-256 d80ab40b98f76c2026dd4a1d7e214d80ae272b0fc131cba76eede4463b6c6cd0. [Generated source](../generated/pass-001/game.asm). State in [state.json](state.json). Disk at handoff 19 GiB free, 92 MiB in pass1 including local snapshots and retained evidence. No separate scratch tree.

### Evidence and scope

- [prepare.py](pass1/prepare.py) and [vectors](pass1/vectors.txt) record toolkit opcode lengths and static discovery using NMI $FE47, reset $FDD3, IRQ $F9E4. Reset initializes PPU/RAM and the main entropy loop, IRQ saves registers and dispatches via $45, NMI schedules work and $F64D. 53 candidates within 3000 visits, no diagnostics or budget stop. analysis.pointers used at physical $1F664, count 10. Control flow validated from the actual $CC35 pull/pull and indirect transfer.
- [play.py](pass1/play.py) uses zero detail capacity with aggregate coverage. Detail drops are expected. All 22 runs had zero aggregate drops, no completed route hit an execution budget. Separate sessions cleared before stepping. Earlier level5 long capture attempts interrupted externally after successful level2–4, with no evidence used from the incomplete captures. Replaced with shorter hall route from clean ride. Clean early snapshot exports are local to pass1. Pre-story intended buttons were ineffective, the corrected replay is in scenarios. The extra test.ppm was a neutral frame-240 license check. Broad normal play reached the coaster and pause inputs. Artificial progression visited all remaining rides, castle hall and later rooms, boss and terminal sequence. Final extended boss play added 44 starts. Further play is unlikely to settle isolated unlabeled helper boundaries.
- [find.py](pass1/find.py) checks physical identities against actual observed aliases, preserving full contexts in scenario JSON. $FD68 saves at $2B using the current tag at $8000. $FDA2 and $FD8B set MMC3 registers 6 and 7 to successive IDs, $30–$3D wrapping to banks 0–13. Transient mismatched pairs occur in fixed code. Static switched views use the even/odd pairs, fixed 14/15 leave unrelated slots unknown. [graph.py](pass1/graph.py) and [parents](pass1/parents.txt) track static parent or first sample for every graph instruction (decimal physical offsets, bank keys hexadecimal in evidence). Traversal stops at indirect jumps, terminators and $CC35 inline lists. Immediate bank-select/call and checked fixed call contexts supplement this. $E98B specifically uses the five $E995 bank selectors. Audio $8171 doubles command IDs, dispatches via $8D50 before pitch data at $8DA4. IRQ $F9FF provides sequence pointers to words at $FA11. Neither table values alone nor any untraced edge count as observations.
- Inspected branch and handler boundaries for conflicts, including embedded helpers at $8D0F in bank 2 and $A4DB in bank 9. $A288 in bank 3 dispatches twelve entries before the sprite values indexed at $A2A3. A longer pointer interpretation enters data. Branches with flags set by immediate constants or the $A4DB callee do not justify fallthrough at bank 0 $90C7, bank 9 $A7E7 and $BD3D, bank 14 $DAD3 and bank 15 $F088. Bank 6 $9728 terminates the out-of-range sprite path before aligned pointer pairs. Refined graph had no illegal opcode, interior entry or inline table conflict.
- [Gap review](pass1/gaps.py), [pattern check](pass1/bound.py), [idiom scan](pass1/check.py), [decisions](pass1/mapping.py) and [annotation](pass1/apply.py) cover boundaries and consumers. Large blocks show regular repeated level tiles, pointer and sprite records, note streams or DMC bits. Code-like runs checked in context, e.g. bank 6 $8FB6 and $8FE1 are queue writers and bank 3 $A5B4 is a live static call from $F391. Generic data claims only non-code, not a single format, dead space or exact generator. Paired word and byte reads, return boundaries and nearby handlers constrain short arrays. Untraced helpers with coherent paired movement, register, hardware or stack contracts are Static. Structural review should revisit them if new contradictory control flow appears.

### Handoff

Next full commentary should review all current source including dispatch and helper contracts. Redirect can compare the residual calls and tails against adjacent object motion, sound stream and mode routines. In particular check if $8984 in bank 12 is an independent argument reader, whether $8F8F in bank 0 intentionally joins its successor with a changed accumulator, and whether the apparent $F717 tail ever forms part of a structurally consistent mode transition. Isolated RTS bytes still lack discriminating entry or record evidence. No classification from mere adjacency or valid decoding. No archive, publication or toolkit edits.

|PRG bank|Code|Data|Unknown|Fetched code bytes¹|
|---|---:|---:|---:|---:|
|00|5822|2367|3|1299|
|01|0|8192|0|0|
|02|3510|4682|0|1429|
|03|1049|7143|0|320|
|04|0|8192|0|0|
|05|0|8192|0|0|
|06|5377|2815|0|1720|
|07|0|8192|0|0|
|08|6424|1768|0|1289|
|09|7322|869|1|1747|
|10|7514|677|1|607|
|11|6043|2143|6|1021|
|12|3372|4815|5|2611|
|13|0|8192|0|0|
|14|4991|3201|0|2796|
|15|7148|1039|5|3940|

¹ Lengths of instructions with sampled start fetches, including artificial runs. The header contributes 16 Data bytes. Each CHR bank 0–15 in 8 KiB units contributes 8192 Image bytes. Neither has code or unknown bytes.

Physical gaps, half-open, and CPU aliases in decimal bank order

- [00F9F,00FA2) PRG 0 $8F8F, 3 bytes
- [1319C,1319D) PRG 9 $B18C, 1 bytes
- [14C8A,14C8B) PRG 10 $8C7A, 1 bytes
- [179A3,179A6) PRG 11 $B993, 3 bytes
- [17EB7,17EBA) PRG 11 $BEA7, 3 bytes
- [18080,18081) PRG 12 $8070, 1 bytes
- [18994,18998) PRG 12 $8984, 4 bytes
- [1ED56,1ED57) PRG 15 $ED46, 1 bytes
- [1F727,1F72A) PRG 15 $F717, 3 bytes
- [1FDE2,1FDE3) PRG 15 $FDD2, 1 bytes

## Round 1 redirect, pass-001

[Plan](redirect/r01-contracts/plan.md), [bank and reference scan](redirect/r01-contracts/peers.txt), [mirrored return comparison](redirect/r01-contracts/windows.txt), [castle cell check](redirect/r01-contracts/checked-cells.txt) and [complete ledger with rejection review](redirect/r01-contracts/handoff.md). Six ready proposals for 17 bytes including the mirrored raft return, four blocked singletons. [Lead records](leads.json) cover all 21 unchanged unknown bytes. No new observations or map changes.

## Round 2 disassembly — pass-002, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides four unresolved bytes. 58,589 Code and 203,567 Data including 131,072 Image. All 1,717 regions have evidence, 45 labeled. Kept all 1,711 pass-001 records unchanged. Added IDs 1712–1717 with Static provenance only. No new observations. Existing 8,583 sampled starts cover 18,779 code bytes including artificial routes, leaving 39,810 code bytes statically inferred without samples. Reviewed all 22 prior scenarios. Ordinary play through the coaster plus artificial later rides, castle, boss, finale and credits already cover the representative milestones. The ineffective early input attempts were superseded. No outstanding late shortcut. Replaying them or forcing a stub would not establish structural intent. No new inputs or edits.

[Verification](pass-002-verification.json) passed after map.load, map.annotate, map.validate, map.save, map.export and python3 run.py checkpoint pass-002. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 42d12478a5cbf270d784a7f9bb16c19185e27e881ed1c7771ef6dbc1b2cd9c65. [Source](../generated/pass-002/game.asm) d5097389f56ff499b727a3b88d342fb923a9a121eadb32ec72f26d00889956c3 rebuilt byte-identically against 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319. Disk 19 GiB free, no scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Verification decisions

[Leads](leads.json), [prior contracts](redirect/r01-contracts/handoff.md), [bank-aware checks](pass2/review.py), [results](pass2/results.txt), [annotations](pass2/decisions.json) and [routes](scenarios.json). Source lines refer to the unchanged pass-001 reading copy 8fc2abfaa95eedc585f47978d06b738ca8a71b0d06d1ae78c701d3dcab3abbbd. Half-open physical spans include header. Effective MMC3 banks in slot order, * unconstrained. Independently inspected adjacent code and each proposed downstream path. All destinations already mapped. No new inline-table crossings, selectors or inferred live callers. All six verified structurally, no retry unless contradictory entry or data evidence emerges.

- R1-Vertical [00F9F,00FA2) 0/1/14/15 $8F8F. Lines 3010–3122. Opposite helper skip, exact borrow and commit verified for A=$10 from $01/$08 to $00/$E8 and $01/$28 to $01/$18. The nested call returns to the common stores.
- R1-Raft [1319C,1319D) 8/9/14/15 $B18C. Lines 17118–17435. Class minus one selects slots 2 and 4 for steep slopes. Opposed sign branches and pushes, same sound and stop, reversed sprite stores and signed tilt across 37 bytes ending at the same jump predict the parallel $B0F1 return before the next dispatch target. Both handlers can branch to $B0F1. The later return has no proven edge.
- R1-Duel [179A3,179A6) 10/11/14/15 $B993. Lines 27459–27925. The pair of jumps selects either update plus display or only display. $BACE and $BB32 repeat the latter. $CC35 consumes its own return, leaving the action stack balanced. Volley independently bounds the tail.
- R1-Probe [17EB7,17EBA) 10/11/14/15 $BEA7. Lines 20240–20285, 26091–26134 and 28378–28525. For classes 0,1,3 the adjacent slope routine gives 1,$0F,$0F. For 5/6 it gives $0F when unarmed or 1 on retention or redirection. Class $0F survives CMP #5. All six cases clear Z. The zero-result stub separately matches the immediate return at $BEC9, the adjacent load/return boundary and zero-sensitive sampling interface. No connection asserted to the rebound BEQ. Lower confidence because three-byte literal tables occur locally, though the nearby particle index cannot reach here.
- R1-Voice [18994,18998) 12/13/14/15 $8984. Lines 28770–28791, 28887–28895 and 30156–30335. Y goes from $FF to 0 on first command and survives dispatch. Twenty corresponding fetch sites, with duration and tuning storing A before a separate cursor advance, support an argument reader returning at Y+1 with X intact. No direct dispatch claim.
- R1-Mode [1F727,1F72A) */*/14/15 $F717. Lines 37517–37855. Same target as $F773 and $F78C. Under the opening stack, $F838 advances 0 to 1 step 0, allowing setup to choose 5 and exit to 0. Timeout chooses 7, Start via blink chooses 8. Neither establishes this entry.

### Remaining intervals and next review

Retained four blocked leads after checking the primary boundaries against the [prior rejection review](redirect/r01-contracts/handoff.md). Each physical span contains one $60. No discriminating code or generic non-code pattern locally.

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

## Round 3 disassembly — pass-003 with four user-authorized exceptions

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes four one-byte Manual Data exceptions. Structural evidence still supports 262,156 bytes. The other four have unknown meaning and remain ambiguous between an RTS and non-code. No new reachability, execution or data-use evidence. No new investigation, gameplay or changes to the historical lead decisions.

The restored state and current map each matched pass-002 exactly. Their physical complement including the header was `[[85130,1],[98432,1],[126294,1],[130530,1]]` in decimal offset and length. The user explicitly waived the structural proof requirement for these bytes only. Each contains $60. Applied map.annotate with Manual provenance, zero structural confidence and no label or execution view. Prior ambiguity from the [round 2 review](redirect/r02-singletons/handoff.md) follows, using half-open hexadecimal file intervals and effective MMC3 slots in CPU order.

|ID and lead|Physical interval|Banks and CPU|Unresolved interpretation|
|---|---|---|---|
|1718 R1-Drop|[14C8A,14C8B)|10/11/14/15 $8C7A|Three words end here. A fourth would overlap DEC. No default return established.|
|1719 R1-AudioReturn|[18080,18081)|12/13/14/15 $8070|Both command slots already select the previous return.|
|1720 R1-VelocityReturn|[1ED56,1ED57)|*/*/14/15 $ED46|The parallel subtraction sequence supports only the preceding return.|
|1721 R1-ResetReturn|[1FDE2,1FDE3)|*/*/14/15 $FDD2|The mapper helper already returned and reset begins one byte later.|

All 1,717 earlier regions are unchanged. The 1,721 regions cover each physical byte exactly once. Code 58,589, Data 72,499, Image 131,072. Each PRG bank 0–15 and each CHR bank 0–15 has 8,192 classified and zero unknown. The header has 16 classified and zero unknown. PRG 10 gained one Data byte (678 total), PRG 12 one (4,816), PRG 15 two (1,041). Sampled code coverage remains 18,779 bytes.

map.validate passed before and after annotation. map.save, map.export and `python3 run.py checkpoint pass-003` succeeded. [Verification](pass-003-verification.json) confirms a byte-identical rebuild. State, current map and [checkpoint](../maps/pass-003.json) SHA-256 `0302de0650f2c5e505e006a31fb43be6610fdc71ad20e284fa8f7714d7080aab`. Unchanged input SHA-256 `116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319`. [Assembly](../generated/pass-003/game.asm) SHA-256 `53738bbff7ffe30e7fc75d7b1f83275ce55465495b7abef8d4a6569b27d8ac49`. Current-source commentary and editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Retained pass-003 handoff](pass3/handoff.md).
