# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized NES workspace, no prior checkpoint or lead. Baseline pending.

## Round 1 disassembly · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).


| Physical group | Code | Noncode | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0/1 | 77 | 16307 | 0 |
| PRG 2/3 | 6398 | 9986 | 0 |
| PRG 4/5 | 3251 | 13133 | 0 |
| PRG 6/7 | 77 | 16307 | 0 |
| PRG 8/9 | 77 | 16307 | 0 |
| PRG 10/11 | 1308 | 15075 | 1 |
| PRG 12/13 | 77 | 16307 | 0 |
| PRG 14/15 | 10857 | 5527 | 0 |
| Each CHR 0–15 | 0 | 8192 | 0 |
| Total | 22122 | 240037 | 1 |

Only file offset $17E78 remains unknown (PRG bank 11, $BE68 under [10,11,14,15]). Rounding hides this gap. All 553 regions have evidence. No commentary review yet. Accepted instruction starts total 5085 (10117 instruction bytes), including 4468 (8905 bytes) from unpatched gameplay. See [routes and incremental observations](scenarios.json), [gameplay](gameplay.md) and [investigation](investigation.md). No incoming leads. No toolkit issues found in [the issue log](toolkit-issues.md).

Baseline and [pass-001](pass-001-verification.json) both verified byte-identical SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. Validated [state](state.json), [current export](../maps/current.json), [checkpoint](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). Next review the stranded RTS and audit inferred data boundaries independently. Preserve any structural corrections before the next verified checkpoint.

Physical 8 KiB PRG bank detail, code/noncode in bank order 0 through 15. Unknown is zero except one byte in bank 11.

    0/8192 77/8115 4232/3960 2166/6026 2339/5853 912/7280 0/8192 77/8115
    0/8192 77/8115 0/8192 1308/6883 0/8192 77/8115 2891/5301 7966/226

## Round 1 · commentary active

Input pass-001. No lead IDs consumed or produced in disassembly. Preserve the one-byte gap for redirect.

## Round 1 commentary · current-source readability complete

Input/output structural checkpoint pass-001 unchanged. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). All 22122 code bytes and 240037 noncode bytes reviewed, plus an explanation for file $17E78. No classified ranges deferred. [Scope and examples](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json) and [verification](../commentary/verification.json). Fresh byte-identical SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. Editorial audit pending. No leads consumed or produced. [Redirect questions](../commentary/uncertainties.md) include the duplicated movement sum, biased lookup bases and vehicle cleanup behavior. No toolkit issues found in [report](toolkit-issues.md).

## Round 1 · redirect active

Input pass-001 and round 1 commentary, no incoming leads. Review the single unknown, mixed regions and commentary questions.

## Round 1 redirect · ready for independent review

Input pass-001, no incoming IDs. [Attempt and ledger](redirect/r1-movement/results.md), [leads](leads.json) R1-01 through R1-04. One Static byte proposed based on duplicated movement exit and adjacent specialized Brake copy. Three data evidence refinements. Zero accepted here. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). Only $17E78, PRG 11 $BE68 [10,11,14,15]. 22122 code, 240037 noncode. [Scenarios](scenarios.json) add remaining districts, pickup reward and warp with 172 further artificial instruction offsets within classified code. No changes to pass-001 map, ROM, verification or source. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · disassembly active

Resume pass-001 with R1-01 through R1-04 from r1-movement. Review independently.

## Round 2 disassembly · structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) from pass-001, [validation and rebuild](pass-002-verification.json), [assembly](../generated/pass-002/game.asm), [state](state.json), [current export](../maps/current.json). Internal map and exported map validated. Byte-identical SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. All 560 regions contiguous and annotated with evidence. Code 22123, noncode 240037. PRG bank 0 through 15 code/noncode, zero unknown in every bank. Header 0/16 and each CHR bank 0 through 15 0/8192.

    0/8192 77/8115 4232/3960 2166/6026 2339/5853 912/7280 0/8192 77/8115
    0/8192 77/8115 0/8192 1309/6883 0/8192 77/8115 2891/5301 7966/226

Reused [scenarios](scenarios.json) including all districts, dismissal, completion rollover, warp and goods. No separate boss or credits contract identified. No new replay or edits to emulated state. Counting saved traces including redirect gives 5257 distinct instruction starts covering 10479 bytes, including 4468 starts and 8905 bytes unpatched. Pass-001 provenance preserved, additional patched observations remain external. [Independent checks](pass2.py) against pass-001, [original evidence](redirect/r1-movement/results.md), [lead history](leads.json). All four verified. Reopen only for conflicting evidence.

* R1-01 — Static RTS at $17E78 ($BE68, [10,11,14,15]). Earlier rejection excluded fallthrough and known direct entries. It left structural identity open. Reconstructing from $DC08–34 with only JMP $BE93 inserted predicts every byte, including the exit. Three JSRs confirm the fixed subroutine contract. Independently, changing Brake’s internal return to JMP $BE39 and adjusting two branches by +2 reproduces the entire adjacent Coast. Branch and jump to Coast bound the inferred return. A spacer would match that prediction by coincidence without alignment or marker support. No entry established, no historical sequence implied.

* R1-02 — Corrected $6349–4A generic Data [2,3,14,15]. Two indexed operand bases after RTS. ROR abs crosses the separate initialization entry. The ten INYs from $A44F leave Y=10×(precinct+1), unchanged by TYA. Effective pairs at $6353 plus multiples of ten through $637B are A56F A38D A900 BB85 6885 in file order, all instruction bytes. Intended meaning unresolved.

* R1-03 — Separated both grid copies and bias. In [2,3,14,15] frame×32 from $A899 spans 116 records to $B719, with 116 bias bytes before the $B78D consumer. In [4,5,14,15] $AFC5 gives the same 3712 bytes then diverges. The heading path supports 16 shapes with even test offsets 0–30. No claim of selection across the copy. Periodic sparse tail remains Data.

* R1-04 — Separated two Text records at $7CE8–7D31 and $7D32–7D7F. The pickup handler in [4,5,14,15] requests $BCD8 and $BD22 under [2,3,14,15], waits for video acknowledgement and switches back after each. TransferText consumes 01 row column at (7,7) (13,5) (15,4) then (17,5) (19,5) (21,3) with a zero ending each message. The saved artificial goods frame confirms both. Nineteen icon patterns precede them and periodic markers follow. Final icon use unresolved.

Next update the reading copy and inventory for these changed boundaries, review redirect findings on turns and braking, and run editorial audit before final completion. No commentary files changed this pass. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 2 · commentary active

Input pass-002 with R1-01 through R1-04 verified. Preserve round 1 and update all affected dependencies.

## Round 2 · commentary complete and redirect active

Pass-002 unchanged. [Current commentary](../commentary/progress.md) incorporates R1-01 through R1-04. No new IDs. [Verification](../commentary/verification.json) byte-identical, reading refreshed. All 560 regions covered. Redirect input pass-002, zero unknown bytes.

## Round 2 · redirect complete

Pass-002 [ledger](redirect/r2-boundaries/results.md) has zero unknown bytes. Compared all saved fetches with generated instruction boundaries and physical banks, checked direct targets and reviewed remaining selector questions. R1-01 through R1-04 remain verified. Zero new proposals or acceptances. No toolkit issues found. Next gate is final editorial acceptance and verification.

## Round 2 · terminal handoff for Motor City Patrol

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and final editorial acceptance complete. Input and output [pass-002](../maps/pass-002.json), 22,123 code and 240,037 noncode bytes. The configured store and map validators passed. [Checkpoint rebuild](pass-002-verification.json) and [current-source verification](../commentary/verification.json) both match the original. [Editorial audit](../commentary/audit.json) passed for all 560 regions and 641 unit records. See [findings](../commentary/editorial-audit.md), [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm).

[Leads](leads.json) R1-01 through R1-04 verified, none outstanding. [Final redirect](redirect/r2-boundaries/results.md) checked 5,257 observed instruction starts, including artificial scenarios. The retained return remains a static inference. Selection of icon 18, an exceptional turn and some data meanings remain [uncertain](../commentary/uncertainties.md). No toolkit issues found in the [issue report](toolkit-issues.md).

[Archive options](../archive-options.json) retain the investigation plan, both redirect results and earlier commentary handoffs. Only duplicate earlier commentary instructions are designated for omission. No archive, cleanup or publication performed.
