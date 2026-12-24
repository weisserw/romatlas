# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace, no baseline or prior checkpoint, no incoming leads.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded percentage. The one-byte gap is physical [0x7058,0x7059), PRG 3 CPU $F048, fixed CNROM [0,1,2,3]. No incoming leads. [Internal state](state.json), [current map](../maps/current.json) and [pass-001 map](../maps/pass-001.json) identical at handoff. map.validate, stock map validation, generation and byte comparison passed for [pass-001](pass-001-verification.json) and [raw baseline](baseline-verification.json). [Rebuilt local source](../generated/pass-001/game.asm). All 121 regions carry Static structural evidence. Commentary and readability review pending.

| File section | Code | Non-code incl. Text/Image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 8043 | 149 | 8192 | 0 |
| PRG 1 | 6647 | 1545 | 8192 | 0 |
| PRG 2 | 2534 | 5658 | 8192 | 0 |
| PRG 3 | 1664 | 6527 | 8191 | 1 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| Total | 18888 | 46663 | 65551 | 1 |

[Runtime checklist](scenarios.json) and [manual notes](gameplay.md). Controller-only title, Fun House and all four built-in shortcuts reached five distinct stages. The short chord failed, the 40-frame hold succeeded. [Boss](r1/boss830.png), [ending](r1/ending1039.png) and [game over](r1/gameover929.png) via separate RAM edits. No register edits. Retained sample union covers 3,140 starts / 6,276 instruction bytes, of which controller-only samples cover 2,957 / 5,883 and artificial samples 1,749 / 3,467 with overlap. Every retained start matches a mapped instruction. Lower bounds from 40 sample windows, first 1,000 only on Fun House and Castle action pages. Zero aggregate drops, deliberate capacity-zero detail drops, no cited sample hit budget. Remaining fights, item routes and post-ending screens not pursued after obtaining the distinct stage systems and terminal sequences. No evidence they would distinguish the isolated audio byte. Snapshots and selected captures local in r1/. Free space 23 GiB, scratch 6.3 MiB.

[Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001, map 93dc7bb6, one unknown at file $7058. Coordinator checked unique coverage and reported rounded percentage before commentary. No ready leads consumed.

### Round 1 commentary — current-source scope complete

Pass-001 in and out, map and state 93dc7bb6 unchanged. [Handoff](../commentary/progress.md), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). Fresh byte-identical rebuild, source 28eb83a4. Full current review covers all 122 entries and 623 units including the unknown boundary. No deferred classified ranges, final audit reserved. No ready leads consumed or produced. R1-AUDIO remains open at file $7058. The two candidate pointer pairs inside five-byte scrolling events are independent distance and Y fields. [Sound and stack comparisons](../commentary/uncertainties.md) for redirect. 23 GiB free, scratch 6.3 MiB.

## Round 1 — redirect active

Input pass-001 and verified commentary 28eb83a4. Investigate R1-AUDIO and review residual evidence.

### Round 1 redirect — pass-001 incomplete

Resumed [r1-audio](redirect/r1-audio/plan.md) on unchanged map/state 93dc7bb6, source 28eb83a4. The [rejection review](redirect/r1-audio/review.md) combines the saved reference, template and stream checks with a split-stack walk and indexed operand bounds. Neither an orphan return nor generic non-code has a discriminating contract. [Leads](leads.json) adds R1-AUDIO blocked, none ready. Proposed 0, accepted 0. 65,551 / 65,552 classified, only [0x7058,0x7059) PRG 3 CPU $F048 [0,1,2,3] remains. [Checklist](scenarios.json) now includes End screen and artificial title restart. Coordinator rejection review pending. Disk 22 GiB free, scratch 6.9 MiB.

### Coordinator rejection decision and final editorial acceptance in progress

Round 1 pass-001 unchanged. Accepted the [R1-AUDIO review](redirect/r1-audio/review.md) after inspecting [control-flow comparisons](redirect/r1-audio/findings.txt), [stack paths](redirect/r1-audio/stack.txt), [stream screen](redirect/r1-audio/streams.txt), ROM bytes and source. The $9AF7 parallel uses a second JSR, where the local return has a stack role. At $F045 the JMP preserves only the outer return. The analogous mapped returns after jumps each have additional entry evidence. This comparison leaves open a redundant RTS but provides no independent epilogue convention. The phrase saves feed stream RAM and the two apparent direct pointers are split across event fields. These checks defeat specific entry arguments without requiring any live caller. Exact bounds alone supply no non-code pattern for the singleton. No corrected inference or productive next test identified. R1-AUDIO remains unresolved with no ready lead. No new disassembly round warranted. Store and stock map validation passed and generated/pass-001 freshly verified byte-identical.

## Round 1 terminal handoff — classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded. The pass-001 bank table remains current. 18,888 code and 46,663 non-code bytes in 121 Static regions. Only file [0x7058,0x7059), fixed PRG 3 CPU $F048 [0,1,2,3], remains ambiguous. No ready [leads](leads.json) after [rejection review](redirect/r1-audio/review.md). Reopen R1-AUDIO with independent evidence of an entry, redundant return convention or non-code structure. No remaining productive investigation identified.

[Pass-001](../maps/pass-001.json), [current map](../maps/current.json), [state](state.json) and frozen commentary inputs match 93dc7bb6. Both validations and the [checkpoint rebuild](pass-001-verification.json) passed. [Final editorial acceptance](../commentary/progress.md) and [audit](../commentary/audit.json) cover 122 entries and 623 units including the explained unknown. [Source](../commentary/source/game.asm) 28eb83a4 [rebuild](../commentary/verification.json) matched all 65,552 bytes and [reading copy](../commentary/reading-after.asm) matches source inside its wrapper. No pending readability work. [Remaining semantic limits](../commentary/uncertainties.md) and [progression](scenarios.json) include the artificial ending and title return. No toolkit issues found. See [report](toolkit-issues.md).

[Archive options](../archive-options.json) retain the redirect plan and decision in addition to standard documents. All 11 Markdown paths accounted for, no scratch Markdown omitted. NES publication evidence in [gameplay](gameplay.md). Free disk 22 GiB, scratch 6.9 MiB. No archive execution, cleanup or publication.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This count includes one user-authorized exception. Evidence supports 65,551 bytes independently (18,888 code and 46,663 non-code, all Static). The exact pass-001 physical complement was [[28760,1]], within the ten-byte limit. State, current map and pass-001 matched 93dc7bb6 and the original 65,552-byte ROM matched workspace SHA-256 before and after.

Only file [28760,28761) = [0x7058,0x7059), fixed PRG 3 CPU $F048 [0,1,2,3], received generic Data via map.annotate (Manual, ID 122, confidence 0). Meaning unknown. The user waived structural proof for this byte only. The $60 between the $F045 tail jump and $F049 service could be a redundant RTS or non-code. No execution or non-code inference follows. [R1-AUDIO review](redirect/r1-audio/review.md) remains unresolved on the merits. No ready [leads](leads.json), no new experiment or reopening. Reused [progression](scenarios.json) through the artificial ending.

| Section | Static | Manual exception | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG 0 | 8192 | 0 | 8192 | 0 |
| PRG 1 | 8192 | 0 | 8192 | 0 |
| PRG 2 | 8192 | 0 | 8192 | 0 |
| PRG 3 | 8191 | 1 | 8192 | 0 |
| CHR 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 8192 | 0 | 8192 | 0 |

Prior 121 regions unchanged. Internal validation, current and checkpoint map validation and [byte-identical rebuild](pass-002-verification.json) passed. [State](state.json), [current](../maps/current.json) and [pass-002](../maps/pass-002.json) match 59648016. [No toolkit issues found](toolkit-issues.md). Hand off pass-002 for commentary.

## Round 2 redirect closeout — pass-002

[Commentary and strict audit](../commentary/progress.md) passed for map 59648016 and source 714db9ae. All 65,552 bytes are mapped, including the sole user waiver at file [28760,28761), fixed PRG 3 CPU $F048. Manual Data leaves the isolated $60 unresolved. The [accepted review](redirect/r1-audio/review.md) found no independent entry, redundant return convention or non-code structure to distinguish the alternatives. R1-AUDIO remains blocked. No research reopened, no experiments repeated and no [leads](leads.json) added, updated or ready. No further disassembly round indicated.

## Round 2 terminal handoff — pass-002 accepted under exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

65,551 Static bytes plus [one user-authorized Manual Data byte](manual-fallback.md). Structural interpretation of that byte remains open. No new execution claims. PRG 3 now has 1,664 code and 6,528 mapped non-code bytes including the waiver. All other bank counts and execution samples remain as in pass-001.

Commentary and redirect took and returned pass-002 unchanged, with no ready leads consumed or produced. [Earlier commentary](round-1/commentary/progress.md) preserved. The [review](../commentary/review.json) matches all mapped ranges with 623 units filling 122 regions. [Strict audit](../commentary/audit.json), [source verification](../commentary/verification.json) and [checkpoint verification](pass-002-verification.json) passed byte-identically. [Reading copy](../commentary/reading-after.asm) matches [source](../commentary/source/game.asm) within its wrapper. No editorial gaps or new toolkit issues found.

Checked the archive.py selection contract against all 17 Markdown files. [Options](../archive-options.json) retain the exception, redirect plan and review and prior commentary conclusions alongside standard documents. Only duplicate historical instructions are marked for omission. US release metadata checked in [gameplay](gameplay.md). Disk free 22 GiB, scratch 6.9 MiB. No archive execution, cleanup or publication.
