# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly

No incoming lead IDs. [Graph reconstruction](graph1.py), [classification and evidence assignment](class1.py), [aggregate counts](class1-result.txt), [independent toolkit discovery checks](check1.py), [replay checklist](scenarios.json) and [game notes](gameplay.md) cover this batch. The classification builder is for the original empty state only and guards against overwriting later work.

* The top vectors at physical 2000A select C005 (balanced save, PPU/DMA, RTI), EFF1 (SEI, serial reset then JMP C11E) and C000 (self-loop). All eight 16 KiB pairs contain identical reset code at relative 2FF1 and vectors at 3FFA. The conditional execution view for each reset copy assumes the selected pair high and low pair 0/1. No low reads needed. STA C000 resets MMC1 before fetching the jump from the fixed last pair. Copies are structurally code even though the normal boot trace uses only the final pair.
* C1CA programs control 1E and PRG 6 using five LSB-first stores per selector. C1FD is the PRG writer. The main contract is [12,13,14,15]. Fixed code may retain unknown low slots. Audited direct PRG calls in [graph](graph1.py). CAB3, CC04, DD76, F17E, F196 and FE80 switch to pair 8/9 for display or numeric assets, CE20, CE94, D06C, DCE6 and E0F6 select course data, D8A1/D8DE numeric rows, FEE5 selects 10/11 for JSR 8400. All restore PRG 6. D00E independently matches that contract. No evidence of execution from course data.
* D187 calls 8000 and CA43. State $29 doubled selects a word at A99E through C5C1, then $2A indexes a handler via C88C/JMP ($10). Fifteen directories with corresponding subgroups and repeated CA60 return boundaries before AAC4. C84A and CC35 also mask command operands into two 16-word dispatches. Handlers form consistent call/return paths with state changes and indexed constants in intervening gaps. [Checks](check1.py) matched all toolkit static candidates for EFF1, C000, C005, C11E, 8400, CA43 and D187 with zero diagnostics or budget exhaustion. Extended closure via instruction lengths from analysis.decode follows both branch sides, direct JSR, JMP and proper returns. No overlaps or illegal stops. Independent helpers include quotient/subtract routines at 975E and 96D4, page clear C507 matching C511/C51B, and FF56 with masked sound selector. Reachability remains open outside sampled fetches.
* D294 and D202 load 18 ten-byte hole descriptors selected by $42. Bytes 4/5 select four 4 KiB pages per PRG pair 0 through 3 then A0/B0 in pair selector 5. CE92 draws from mapped course memory. Repeated map fields respect reset and vector exclusions. B8D4 points to companion records. Non-code review included local operand references, paired tile-pattern variants, stream separators, ranked names via 9E44, threshold rows via D886, 32 CHR pages of repeated plane rows, and the numeric ten-byte trailer between uniform FF and vectors. Generic data makes no assertion of complete field schemas. Details and exact physical splits in [checkpoint map](../maps/pass-001.json).
* [Scenarios](scenarios.json) include natural 1H and 10H. The first ranking edit failed because A413 invokes A3E7. Setting $29/$2A to 00/00 bypassed that reset and selected 18H. For terminal checks state 0A/11 executes 9FD6, A calls 9BC9, increment to 12 hex branches to 9C8F. $02C0 negative identifies the winning human. Both outcomes were seen with artificial state. Every retained sample had zero dropped aggregates. Intentional zero capacity drops event detail. All 3111 physical fetched opcode sites agree with graph boundaries. Mode permutations offer no direct evidence on the remaining interrupt byte.
* Sole residual [1C035,1C036), bank 14 CPU C025, is 40 between RTI at C024 and JSR target C026. C005 entry restores A/X/Y then exits at C024. IRQ actually vectors to C000. No little-endian 25 C0 in PRG and no dispatch or fetch reaches C025. Adjacency and decoding alone leave alternate interrupt stub versus incidental data ambiguous. Redirect should check for independent interrupt entry contracts or a data use, not repeat ordinary play or treat the duplicate byte alone as proof.

### Round 1 disassembly checkpoint pass-001 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal map totals are 28,015 code (6,355 Observed and 21,660 Static), 101,753 Data including header, 1,319 Text and 131,072 Image. Only physical 0x1C035 remains unknown. Rounded percentage does not establish completion.

| Physical unit | Classified | Unknown |
|---|---:|---:|
| Header | 16 | 0 |
| PRG 00 | 8192 | 0 |
| PRG 01 | 8192 | 0 |
| PRG 02 | 8192 | 0 |
| PRG 03 | 8192 | 0 |
| PRG 04 | 8192 | 0 |
| PRG 05 | 8192 | 0 |
| PRG 06 | 8192 | 0 |
| PRG 07 | 8192 | 0 |
| PRG 08 | 8192 | 0 |
| PRG 09 | 8192 | 0 |
| PRG 10 | 8192 | 0 |
| PRG 11 | 8192 | 0 |
| PRG 12 | 8192 | 0 |
| PRG 13 | 8192 | 0 |
| PRG 14 | 8191 | 1 |
| PRG 15 | 8192 | 0 |
| CHR 00 | 8192 | 0 |
| CHR 01 | 8192 | 0 |
| CHR 02 | 8192 | 0 |
| CHR 03 | 8192 | 0 |
| CHR 04 | 8192 | 0 |
| CHR 05 | 8192 | 0 |
| CHR 06 | 8192 | 0 |
| CHR 07 | 8192 | 0 |
| CHR 08 | 8192 | 0 |
| CHR 09 | 8192 | 0 |
| CHR 10 | 8192 | 0 |
| CHR 11 | 8192 | 0 |
| CHR 12 | 8192 | 0 |
| CHR 13 | 8192 | 0 |
| CHR 14 | 8192 | 0 |
| CHR 15 | 8192 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical, ROM SHA-256 90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2. Internal validation, save, portable export and stock validation succeeded. [Frozen map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). No incoming leads. [Graph and unresolved interrupt entry](investigation.md), [scenario evidence](scenarios.json) and [fetch gains](class1-result.txt) distinguish natural tournament/training play and artificial late-hole, green and ending branches. Commentary and editorial work pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blocker to commentary.

### Round 1 redirect · pass-001 · incomplete

No map or state change. Classified 262,159 / 262,160, sole unresolved [0x1C035,0x1C036) at bank 14 CPU $C025. Added [R1-IRQ25 and R1-DATA25](leads.json), both blocked, no ready lead, zero proposed or newly accepted bytes. [Plan](redirect/r1-c025/plan.md), [primary audit](redirect/r1-c025/results.txt) and [compact rejection review](redirect/r1-c025/review.md). Expanded prior checks to stack and alias producers, repeated-return peers, descriptor and course endpoints and DMA. No independent frame or non-code structure distinguished the byte. No promising continuation identified on current evidence. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Final physical coverage at pass-001

Data includes header, text and image bytes. Observed counts the bytes of instructions classified with observed provenance, including artificial scenarios. It is a subset of code. The 8 KiB bank numbers below describe physical storage. All 632 classified regions carry evidence. The commentary inventory also includes the one-byte gap.

| Unit | Code | Data | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 0 | 0 |
| PRG 01 | 9 | 8183 | 0 | 0 |
| PRG 02 | 0 | 8192 | 0 | 0 |
| PRG 03 | 9 | 8183 | 0 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 |
| PRG 05 | 9 | 8183 | 0 | 0 |
| PRG 06 | 0 | 8192 | 0 | 0 |
| PRG 07 | 9 | 8183 | 0 | 0 |
| PRG 08 | 0 | 8192 | 0 | 0 |
| PRG 09 | 9 | 8183 | 0 | 0 |
| PRG 10 | 2043 | 6149 | 0 | 1270 |
| PRG 11 | 9 | 8183 | 0 | 0 |
| PRG 12 | 7743 | 449 | 0 | 972 |
| PRG 13 | 2331 | 5861 | 0 | 107 |
| PRG 14 | 7977 | 214 | 1 | 3489 |
| PRG 15 | 7867 | 325 | 0 | 517 |
| CHR 00 | 0 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

See the [redirect review](redirect/r1-c025/review.md) for the two rejected interpretations of the remaining byte and [coordinator decision](progress.md).

## Round 2 · disassembly · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Loaded pass-001 and independently confirmed its exact complement `[[114741,1]]`, physical [114741,114742) or [0x1C035,0x1C036), fixed PRG 14 at $C025. The user's exception authorized only this byte as unlabeled generic Data with Manual provenance and unknown meaning. The [prior review](redirect/r1-c025/review.md) could not distinguish a detached RTI from data. [R1-IRQ25 and R1-DATA25](leads.json) remain blocked as evidence claims, with no ready leads, new research or reachability claim.

All 632 earlier records are unchanged. Data totals 101,754 including the header and one Manual byte. Code remains 28,015 (6,355 Observed and 21,660 Static), Text 1,319 and Image 131,072. Classified/unknown counts are 16/0 for the header and 8,192/0 for each PRG 00–15 and each CHR 00–15. Only PRG 14 changed, now 7,977 code and 215 data.

Internal validation, save, export and portable validation passed. [Frozen map](../maps/pass-002.json) and [rebuilt source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) with input SHA-256 `90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2`. Commentary refresh pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
