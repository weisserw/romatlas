# Disassembly progress

Workspace initialized. Baseline and classification have not run.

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

Round 1 commentary in progress from pass-001. Batch one fixed pair, header, room data and CHR verified byte-identically. See [commentary progress](../commentary/progress.md). No incoming leads.

Round 1 commentary batch two verified byte-identically. Sound pair complete, questions C1-Voice, C1-Mode and C1-Returns in [uncertainties](../commentary/uncertainties.md). Still in commentary.

Round 1 commentary batch three. Park, story and credits pair verified byte-identical. See commentary/progress.md. No additional lead IDs.

Round 1 commentary batch four. Train and sprite pair verified byte-identical. No new questions.

Round 1 commentary batch five. Castle pair verified byte-identical, questions C1-Vertical and C1-Step. Remaining banks 8 to 11 and final reading and symbol work.

Round 1 commentary batch six. Ride pair 8/9 verified byte-identically. C1-Returns extended to the isolated return byte. Remaining banks 10/11 plus full-source reading and symbol review.

Round 1 commentary batch seven. Actor pair verified byte-identical, C1-Duel, C1-Probe and C1-Returns questions recorded. Reading and symbol review in progress.

## Round 1 commentary complete on pass-001

All 1,721 source regions reviewed, including 58,572 code bytes and boundary notes at all ten unknown intervals. Classification unchanged at 262,139 / 262,160 bytes. No additional runtime coverage claimed. [Handoff and source checks](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [redirect questions](../commentary/uncertainties.md). No incoming leads. C1-Vertical, C1-Voice, C1-Mode, C1-Returns, C1-Duel and C1-Probe cover the ten remaining intervals above. C1-Step concerns the castle class-four adjustment. Fresh verification byte_identical true, source game.asm SHA-256 e9d8470a1c957a708487a84b72498cd214139b590a63940111218117453a6e95, ROM SHA-256 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319. Reading copy refreshed. Final editorial acceptance remains pending. No toolkit issues found, see [report](toolkit-issues.md).

## Round 1 redirect complete on pass-001

Input and output pass-001, no map changes. Checked hashes for input/game.nes 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319, maps/pass-001.json, maps/current.json and analysis/state.json d80ab40b98f76c2026dd4a1d7e214d80ae272b0fc131cba76eede4463b6c6cd0, commentary/source/game.asm e9d8470a1c957a708487a84b72498cd214139b590a63940111218117453a6e95. Existing byte-identical rebuild and commentary verification stand. Classification unchanged at 262,139/262,160 (99.99%). Verified the ten [lead ranges](leads.json) exactly match the 21-byte internal complement. No incoming leads. Consumed C1-Vertical, C1-Voice, C1-Mode, C1-Returns, C1-Duel, C1-Probe and C1-Step. [Handoff and rejection review](redirect/r01-contracts/handoff.md).

New named register, stack and table contracts, indexed-window analysis and matched return sequences support independent disassembly review of R1-Vertical, R1-Raft, R1-Duel, R1-Probe, R1-Voice, R1-Mode (17 bytes proposed Static, zero accepted in redirect). R1-Drop, R1-AudioReturn, R1-VelocityReturn and R1-ResetReturn blocked, one byte each. Grid scan finds class-four cells but no vertical pairs within the tested layouts. Ordinary entry into the anomalous walking loop remains unproved. No new observations, no unvisited later scenario requiring another shortcut, no toolkit issues found, see [report](toolkit-issues.md). Final editorial gate pending.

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

## Round 2 commentary on pass-002

[Handoff](../commentary/progress.md), [questions](../commentary/uncertainties.md), [review](../commentary/review.json), [verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm), [preserved round 1](round-1/commentary/). All 1,721 regions and 2,984 unit records reviewed. Six new static entries and C1-Step clarified. Current-source readability complete and byte-identical. Four unknown bytes remain. Final editorial audit pending.

## Round 2 redirect complete on pass-002, incomplete classification

[Rejection review and ledger](redirect/r02-singletons/handoff.md), [comparison](redirect/r02-singletons/results.txt), [leads](leads.json). Unchanged state and checkpoint 42d12478a5cbf270d784a7f9bb16c19185e27e881ed1c7771ef6dbc1b2cd9c65. 262,156 / 262,160 classified. Zero proposed or accepted. No observations added. Reconstructed preclassification gaps and compared alignment, two-sided return pairs, three-way dispatch lists and doubled selector domains. Duplicate 31-byte calculation predicts one return only. R1-Drop $14C8A, R1-AudioReturn $18080, R1-VelocityReturn $1ED56 and R1-ResetReturn $1FDE2 remain blocked, one byte each. No ready leads. No further supported tests identified. Coordinator rejection review pending. Current readability complete, final editorial gate pending. No toolkit issues found.

## Coordinator terminal handoff after round 2 — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding masks four physical one-byte gaps. [Pass-002](pass2/handoff.md) remains the final checkpoint. Code 58,589, Data including Image 203,567. The [22 scenario records](scenarios.json) cover ordinary early play and assisted later rides, castle, boss, ending and credits. Sampled fetch coverage stays at 18,779 code bytes. No claim of a natural clear.

I reproduced the [comparison](redirect/r02-singletons/results.txt) exactly and inspected the [rejection review](redirect/r02-singletons/handoff.md), prior [matched endings](redirect/r01-contracts/windows.txt), raw boundary bytes and current assembly. All four gaps contain $60. The collective pattern predates final filtering in part, but a one-byte separator at these control breaks would look the same as an independent RTS. Known dual returns demonstrate the idiom. They do not predict a second exit at any of these sites. No uniform non-code run or one-byte record scheme supports generic data. I accept the following limits on the [leads](leads.json).

- R1-Drop at $14C8A follows three words. A fourth overlaps DEC and points to zero data. The inline dispatch consumes the return and the other three-word lists supply no equivalent trailing field.
- R1-AudioReturn at $18080 has the strongest double-return analogue. There both exits serve distinct paths. Here the two pause slots already share the first exit. The doubled index scan excludes the second, and the apparent audio pointer occurs inside a descending pattern.
- R1-VelocityReturn at $1ED56 follows a 31-byte calculation duplicated with only one return before a different operation. The duplicate predicts the first return alone.
- R1-ResetReturn at $1FDE2 follows a complete mapper update. Parallel stores have only a single return and reset initializes its own stack at the following entry.

The tests rule out particular paths. A static role could still be established without witnessing execution, as with the mirrored raft handler. None of these four has that independent structural support. No ready leads, corrected inference or useful new test remains. Resume if a distinct control transfer, parallel ending or data contract emerges. The conditional castle loop remains documented without a claim of ordinary reachability.

Internal store and portable map validated again. Both match the [verified checkpoint](pass-002-verification.json) and frozen commentary inputs at SHA-256 42d12478a5cbf270d784a7f9bb16c19185e27e881ed1c7771ef6dbc1b2cd9c65. [Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 1,721 regions and 2,984 unit records. Rebuild byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found, see [report](toolkit-issues.md). 19 GiB free, no separate scratch tree.

[Archive options](../archive-options.json) retain phase conclusions, redirect plans and historical commentary handoff. Pass-one table and result scratch copies occur verbatim above. Other omissions are superseded editing instructions. US game metadata uses the cartridge match and gameplay sources in [gameplay](gameplay.md). No archive, publication or cleanup performed. Workflow closed with incomplete ROM classification.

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

## Round 3 commentary accepted on pass-003

[Handoff](../commentary/progress.md), [limitations](../commentary/uncertainties.md), [review inventory](../commentary/review.json), [verification](../commentary/verification.json). Frozen state and map equal pass-003. The [reading copy](../commentary/reading-after.asm) differs from [round 2](round-2/commentary/reading-after.asm) only in the four boundary explanations. All 1,721 regions and 2,984 units reviewed. I followed ExpandSprite directory selection, DrainVideoQueue including the length-indexed return words and PackStripColors quadrant placement. No outstanding readability gap. Byte-identical source verified. No leads consumed or produced, checkpoint unchanged. Next is redirect closure only under the user's exception.

## Round 3 redirect closed on pass-003

[Closure handoff](redirect/r03-closure/handoff.md) and [empty pass record](leads.json). All 262,160 bytes mapped, including four Manual Data exceptions of unknown meaning. Reused the unchanged round 2 rejection review. Six verified leads, four blocked, none ready. No new research, tests or gameplay. Final editorial audit and verification remain.

## Round 3 terminal handoff on pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Accepted under the explicit user exception. Structural evidence accounts for 262,156 bytes. The four Manual Data bytes remain unresolved as code versus data. See the [exact ranges and rationale](pass3/handoff.md), [lead outcomes](leads.json) and [closure](redirect/r03-closure/handoff.md). No new execution evidence. The 22 [scenarios](scenarios.json) include assisted progression, with 18,779 sampled code bytes overall.

| Physical PRG bank | Code | Data including exceptions | Manual subset | Unknown |
|---|---:|---:|---:|---:|
| 0 | 5825 | 2367 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 3510 | 4682 | 0 | 0 |
| 3 | 1049 | 7143 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 5377 | 2815 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 6424 | 1768 | 0 | 0 |
| 9 | 7323 | 869 | 0 | 0 |
| 10 | 7514 | 678 | 1 | 0 |
| 11 | 6049 | 2143 | 0 | 0 |
| 12 | 3376 | 4816 | 1 | 0 |
| 13 | 0 | 8192 | 0 | 0 |
| 14 | 4991 | 3201 | 0 | 0 |
| 15 | 7151 | 1041 | 2 | 0 |

Header 16 Data. CHR banks 0–15 each contain 8,192 Image bytes. Both have zero unknown. State and portable map validated. [Checkpoint verification](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) passed byte-identically. The [final review](../commentary/editorial-audit.md) covers 1,721 regions and 2,984 units. [Reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found, see [report](toolkit-issues.md).

[Archive selections](../archive-options.json) preserve the exception, game metadata and phase conclusions. Round 2 editing instructions join the prior superseded instructions and duplicated scratch records in omissions. All 30 Markdown files accounted for. 19 GiB free, 408 KiB editor directory, no separate scratch. No archive, cleanup or publication performed.
