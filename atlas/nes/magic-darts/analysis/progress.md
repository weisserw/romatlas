# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized empty state (next_id 1), no checkpoint or incoming leads. Baseline pending. Initial free space 24 GiB, no scratch directory.

Baseline inspection and verify succeeded on the configured release binary. Raw map SHA256 423470bf859691abf5f4b03ea69fe4bcc5258cf4edc06dc19d77680cef4acb84. Magic Darts title and MMC1 reset context [0,1,14,15] confirmed. No incoming leads. Investigating mode dispatch and terminal routes.

## Round 1 · disassembly handoff · pass-001

Initial empty state → [baseline](baseline-verification.json) → [pass-001 verified](pass-001-verification.json). Internal validation, export, stock map validation, generation and byte-identical rebuild succeeded. Current and checkpoint map SHA256 00ac3d2f5e595f4ef97f7c8f352c880cce5ebff708019c4c6a0355000c8a7434. No incoming or outgoing lead IDs. Incomplete. Hand off to full current-source commentary.

[Investigation and residuals](investigation.md) · [scenarios](scenarios.json) · [gameplay](gameplay.md) · [toolkit report](toolkit-issues.md). No toolkit issues found. 1020 evidence regions, 144 labels. Natural startup, menus, 301, four-CPU Watch Mode. Edited 301 Finish to Winner, Half It, Clock, Count Up round 8 and High Score to title. Bounded aggregate windows captured 3900 opcode starts covering 8803 bytes, of which 7634 were observed naturally. Other structural claims use static flow, matching service and copied-engine contracts, directories, displays, sound streams, aligned runs and iNES layout. No inferred natural selection. Unknown intervals in hex [3E20,3E22), [3E48,3E4A), [CAFD,CAFE), [CDD3,CDDC), [1CAFD,1CAFE), [1CDD3,1CDDC) are extra returns and an ambiguous sound debug tail. Disk check 24 GiB available and 188 KiB scratch.

ROM classification: 99.99% (262136 / 262160 bytes classified; 24 bytes unknown).
Code 32026 noncode 230110 {'Data': 35647, 'Code': 32026, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 144

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 979 | 8188 | 4 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3434 | 4748 | 8182 | 10 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3434 | 4748 | 8182 | 10 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

## Round 1 · commentary in progress

Input pass-001, 24 unknown bytes, no incoming lead IDs. Full current-source review pending.

### Round 1 · commentary handoff · pass-001

[Progress](../commentary/progress.md), [inventory](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [redirect questions](../commentary/uncertainties.md). All 1,026 records reviewed, including six gaps. No classified ranges deferred. The fresh 262,160-byte rebuild matches the input and the reading copy is current. Maps and observations unchanged, 24 bytes remain unclassified. The apparent sound debug calls use interfaces inconsistent with the actual game service targets. See the questions for offsets and distinctions. No toolkit issues found ([report](toolkit-issues.md)). Editorial acceptance still pending. No lead IDs consumed or issued.

## Round 1 · redirect in progress

Input pass-001 and verified commentary, no incoming lead IDs. Investigate the six physical gaps in uncertainties.md.

## Round 1 · redirect handoff · pass-001 unchanged

Verified commentary and pass-001 input. State, current map and checkpoint hash still 00ac3d2f5e595f4ef97f7c8f352c880cce5ebff708019c4c6a0355000c8a7434. [Plan](redirect/r1-structure/plan.md) and [exact complement, investigation and rejection review](redirect/r1-structure/review.md). No IDs consumed. [R1-01 ready](leads.json) proposes 18 Static bytes in two copies of an incomplete debug mask test. The earlier CFG failure applies to runtime continuation. Independent mask state, redundant jump precedent and the DMC consumer boundary support the narrower fragment. Six extra RTS bytes remain ambiguous after addressing, dispatch and layout checks. No additional progression route suggested by the scenario review. No new execution or accepted bytes. 262136/262160 classified, 24 unknown. Return to disassembly for independent review. Disk 24 GiB free, scratch 188 KiB.

## Round 2 · disassembly in progress

Input pass-001 and R1-01. Preserve prior commentary for carry-forward.

## Round 2 · disassembly handoff · pass-002

Input pass-001 → [pass-002](../maps/pass-002.json). [R1-01](leads.json) verified, +18 Static code bytes, no new leads. [Independent checks](r2/verify.py) confirm the preset RTS, $E3 sentinel test and matching relative and absolute destinations at the $CDCC DMC boundary in both upper views. New IDs 1021 and 1022. All 1020 prior regions compare equal by ID. Internal validation, save, export, stock validation, generation and [byte-identical verification](pass-002-verification.json) succeeded. State, current and checkpoint SHA256 d9fa958a17bc523b97923a12ac4e552932ee5afca8bf3139ae1cdfa43a824b0f. Disk 24 GiB free and 188 KiB scratch before and after. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Incomplete despite rounding. Physical gaps [03E20,03E22), [03E48,03E4A), [0CAFD,0CAFE), [1CAFD,1CAFE) remain ambiguous between empty returns and separators. Reused [gameplay](gameplay.md) and [scenarios](scenarios.json), including natural 301 and Watch, edited Winner, Clock, Half It and Count Up to High Score and title. No further campaign or terminal milestone identified. Alternate countdown lengths and double rules share the match flow and offer no evident route to those bytes. No new execution. Sampled coverage unchanged at 3900 starts and 8803 bytes, 7634 bytes natural. Commentary next, update both former raw mask gaps and nearby stale references. Prior commentary untouched.


ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).
Code 32044 noncode 230110 {'Data': 35647, 'Code': 32044, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 146

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 979 | 8188 | 4 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3443 | 4748 | 8191 | 1 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3443 | 4748 | 8191 | 1 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

## Round 2 · commentary in progress

Input pass-002, R1-01 accepted. Preserve pass-001 commentary and update affected source and inventory.

## Round 2 · commentary handoff · pass-002

[Prior tree](round-1/commentary/) preserved. [Review](../commentary/progress.md) covers all 1,026 entries and 1,370 units. R1-01 incorporated in both upper views with corresponding preset, editor and DMC references. No classified work pending. [Rebuild](../commentary/verification.json) matched all 262,160 bytes. [Reading copy](../commentary/reading-after.asm) refreshed. [Four gaps](../commentary/uncertainties.md) still account for six ambiguous bytes. No new lead IDs, observations or map changes. No toolkit issues found ([report](toolkit-issues.md)). Redirect next. Editorial audit pending.

## Round 2 · redirect in progress

Input pass-002 and verified commentary. R1-01 resolved. Review remaining six bytes against unchanged and new evidence.

## Round 2 · redirect handoff · incomplete

[Pass-002](pass-002-verification.json) unchanged. [Commentary verified](../commentary/verification.json) and current-source review complete. [R1-01](leads.json) already verified. No added or updated leads, zero newly proposed or accepted bytes. [Review and exact complement](redirect/r2-delta/review.md) rechecked the accepted mask tests and tested alternate-bank continuations. Only existing returns end at the residual sites. Four gaps, six bytes remain ambiguous as empty returns versus separators. No actionable continuation found. Coordinator rejection review pending. No toolkit issues found ([report](toolkit-issues.md)).

## Final editorial handoff · pass-002 · incomplete classification

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for all 1,026 records and 1,370 units. Corrected sound dispatcher and period symbols, editor controls and DMC extent notes. Fresh [verification](../commentary/verification.json) matched all 262,160 bytes. [Reading copy](../commentary/reading-after.asm) refreshed and checked. No classified work deferred. [Six unknown bytes](redirect/r2-delta/review.md), maps, execution evidence and lead status unchanged. No toolkit issues found ([report](toolkit-issues.md)).

## Coordinator terminal handoff · pass-002 · classification incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

The rounded figure includes 32,044 code and 230,110 non-code bytes. All 1,022 annotated ranges have evidence and are disjoint. Sampled execution covers 8,803 bytes, including 7,634 from natural routes. [Scenarios](scenarios.json) retain the separate edited routes through Winner and High Score. No further distinct progression milestone was identified.

I accept the [round 2 rejection review](redirect/r2-delta/review.md) after comparing the [earlier checks](redirect/r1-structure/review.md), source, pointer and branch results, indirect jump arithmetic and reproduced [alternate-bank results](redirect/r2-delta/result.txt). Physical $03E20–21 and $03E48–49 each repeat a completed return twice. The 40-byte spacing does not continue, and both gaps already start at even addresses. The singles at $0CAFD and $1CAFD duplicate the same engine layout. The established fill spans use zero. Neither these short runs nor the lack of literal entries distinguishes separators from independent RTS stubs. The computed shift suffix stays within $C5BF–C6BE even allowing an arbitrary byte subtraction. No accepted bank-switch fallthrough enters these gaps. This leaves arbitrary address construction unproven. A distinct entry or supported separator convention could reopen individual bytes. In contrast, [R1-01](leads.json) has an independent sentinel producer and convergent transfers to a consumer-established boundary. Its acceptance supplies no new entry here. No outstanding ready leads or justified next test remain.

[Checkpoint verification](pass-002-verification.json), current map, internal state and frozen commentary baselines agree. Both map validators passed. [Final editorial audit](../commentary/audit.json) and [rebuild](../commentary/verification.json) match the unchanged ROM and current [source](../commentary/source/game.asm). The [reading copy](../commentary/reading-after.asm) matches fresh expansion. See [editorial findings](../commentary/editorial-audit.md) and [remaining questions](../commentary/uncertainties.md). No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) account for all 19 Markdown files under the selection contract. Both redirect plans and reviews and the earlier commentary handoffs are selected. Only superseded instruction copies are explicitly omitted. Game metadata agrees with [gameplay research](gameplay.md). No archive, publication or cleanup performed. Free space 24 GiB, scratch 188 KiB.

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

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Code 32044 noncode 230116 {'Data': 35653, 'Code': 32044, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 146

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 983 | 8192 | 0 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3443 | 4749 | 8192 | 0 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3443 | 4749 | 8192 | 0 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

[Manual decision record](manual-fallback.md). Commentary handoff covers the four replacement entries and references to the former gaps.

## Round 3 · commentary handoff · pass-003

[Commentary](../commentary/progress.md) reviewed all 1,026 records and 1,370 units, including the four [manual exceptions](manual-fallback.md). Six bytes remain unexplained despite full map coverage. No deferred source or new leads. [Fresh verification](../commentary/verification.json) matched all 262,160 bytes and the [reading copy](../commentary/reading-after.asm) is current. No toolkit issues found. Final editorial audit pending.

## Round 3 · final editorial handoff · pass-003

[Editorial acceptance](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 1,026 records and 1,370 units. The fresh rebuild matched all 262,160 bytes and the reading copy was refreshed. The six [manual exceptions](manual-fallback.md) remain unexplained. No change to execution evidence or map. No outstanding editorial work or toolkit issues.

## Round 3 · coordinator final handoff · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map contains 32,044 code bytes and 230,116 non-code bytes. Evidence supports 262,154 bytes. The remaining six are [user-authorized Manual Data](manual-fallback.md) at physical $03E20–21, $03E48–49, $0CAFD and $1CAFD. Their possible use as empty returns or separators remains unresolved. This is full coverage under the batch exception only. The [prior redirect review](redirect/r2-delta/review.md) stands. No new research, execution or lead changes were required. R1-01 remains verified.

The internal and portable validators passed. [Pass-003](pass-003-verification.json) and the [commented source](../commentary/source/game.asm) both rebuilt byte-identically. Checked the [strict audit](../commentary/audit.json) against the source hash, [review inventory](../commentary/review.json), current map and frozen state. All 1,026 records and 1,370 units agree with the [editorial findings](../commentary/editorial-audit.md). The [reading copy](../commentary/reading-after.asm) matches fresh expansion. No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) account for all 26 Markdown files under analysis and commentary. Ten additional documents retain the manual decision, prior handoffs and redirect records. The six explicit omissions are superseded instruction copies. The Magic Darts metadata agrees with the [US cartridge and manual research](gameplay.md). No archive, cleanup or publication performed. Free space 24 GiB and scratch 192 KiB.
