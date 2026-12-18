# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace, no checkpoint or ready leads. Baseline pending. Output and verification pending.

Round 1 interim. Baseline [verification](baseline-verification.json) byte-identical. Validated reset and paired bank selectors, state dispatch and sound bank. Tournament hole 1 and Training 2 hole 10 entered by controller. Artificial hole 18, Game Over and winner screens confirmed. Building internal map from [control flow](graph1.py) and bounded [fetch aggregates](../traces).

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

## Round 1 · commentary active

Input pass-001, verified. Coordinator confirmed the exact single-byte gap at 0x1C035. No incoming ready lead. Review and verification pending.

### Round 1 · commentary complete · pass-001

Input and output map pass-001, unchanged. [Commentary progress](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json). Fresh rebuilt SHA-256 90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2 matches input. Reviewed all 633 regions including the singleton unknown and all 28,015 code bytes, with no classified readability backlog. The full-ROM classification remains 262,159 / 262,160. No lead IDs consumed or produced. No toolkit issues found in this phase. Editorial acceptance remains pending.

Redirect handoff — [uncertainties](../commentary/uncertainties.md) and [gap in source](../commentary/source/game.asm#L8692). Resolve whether another computed address or a supported independent interrupt contract covers physical 0x1C035 (fixed bank 14, CPU $C025). Indexed reads of fixed code in the frame mixer and ranking initializer do not reach this byte. Preserve the NMI, IRQ and ordinary subroutine distinctions. The shot and effect names are static interpretations and do not imply observed execution of every path.

## Round 1 · redirect active

Input pass-001, unchanged map and state, [reviewed source](../commentary/progress.md), [byte-identical verification](../commentary/verification.json). No ready lead from commentary. Reassess isolated C025 and any supported continuations.

### Round 1 redirect · pass-001 · incomplete

No map or state change. Classified 262,159 / 262,160, sole unresolved [0x1C035,0x1C036) at bank 14 CPU $C025. Added [R1-IRQ25 and R1-DATA25](leads.json), both blocked, no ready lead, zero proposed or newly accepted bytes. [Plan](redirect/r1-c025/plan.md), [primary audit](redirect/r1-c025/results.txt) and [compact rejection review](redirect/r1-c025/review.md). Expanded prior checks to stack and alias producers, repeated-return peers, descriptor and course endpoints and DMA. No independent frame or non-code structure distinguished the byte. No promising continuation identified on current evidence. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · coordinator rejection decision

Accepted terminal incomplete for pass-001 after reviewing [both claims](redirect/r1-c025/review.md), [scan and boundary bytes](redirect/r1-c025/results.txt), the VBlank and DispatchIndexed source and the course row guard. The eight vector sets select the loop or the complete save/restore path. The actual RTI consumes its own frame. A second standalone RTI fits the gap, but neither the calling convention nor a replicated stub supports it independently. Identical neighboring returns elsewhere include both a table byte and distinct handlers, so adjacency cannot decide this case. The low-window screen read selects a different physical pair. The slope guard excludes row 25, and the putative return address crosses instruction fields. This excludes those specific routes only. No non-code run or separate field identifies the singleton either. No supported refinement remains for R1-IRQ25 or R1-DATA25. The scenario checklist covers representative progression and both outcomes. Final editorial acceptance pending.

### Round 1 · editorial acceptance complete · pass-001

Unchanged input and output map. [Final commentary notes](../commentary/progress.md) cover 278 revised helper explanations, dispatch and view constants and corrected RAM field aliases. [Audit](../commentary/audit.json) passed for all 633 regions and 1,089 units, [verification](../commentary/verification.json) was byte-identical to input SHA-256 90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2, and [reading-after.asm](../commentary/reading-after.asm) was refreshed. R1-IRQ25 and R1-DATA25 remain blocked. No new leads or toolkit issues. Classification remains incomplete by one byte at 0x1C035. Archive and cleanup were outside this worker's task.

## Terminal handoff · round 1 · classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The rounded display includes a residual at physical 0x1C035, fixed PRG bank 14, CPU $C025. [Pass-001](pass-001-verification.json) is the final checkpoint. Both [lead records](leads.json) are exhausted on current evidence, with no ready follow-up. The [review](redirect/r1-c025/review.md) reproduced exactly after editorial changes. The coordinator revalidated the store and portable map, checked the frozen and live map hashes, all code inventory intervals, both source hashes and the expanded reading copy. See [per-bank totals](investigation.md), [commentary](../commentary/progress.md), [final audit](../commentary/audit.json) and [toolkit report](toolkit-issues.md). No toolkit issues found.

[Archive options](../archive-options.json) preserve the redirect plan and rejection review in addition to the default documents. No unrecognized scratch Markdown remains. The [publication check](gameplay.md) supports the game description. No archive, cleanup or publication performed.

## Round 2 · disassembly · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Loaded pass-001 and independently confirmed its exact complement `[[114741,1]]`, physical [114741,114742) or [0x1C035,0x1C036), fixed PRG 14 at $C025. The user's exception authorized only this byte as unlabeled generic Data with Manual provenance and unknown meaning. The [prior review](redirect/r1-c025/review.md) could not distinguish a detached RTI from data. [R1-IRQ25 and R1-DATA25](leads.json) remain blocked as evidence claims, with no ready leads, new research or reachability claim.

All 632 earlier records are unchanged. Data totals 101,754 including the header and one Manual byte. Code remains 28,015 (6,355 Observed and 21,660 Static), Text 1,319 and Image 131,072. Classified/unknown counts are 16/0 for the header and 8,192/0 for each PRG 00–15 and each CHR 00–15. Only PRG 14 changed, now 7,977 code and 215 data.

Internal validation, save, export and portable validation passed. [Frozen map](../maps/pass-002.json) and [rebuilt source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) with input SHA-256 `90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2`. Commentary refresh pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 · commentary complete · pass-002

Input and output pass-002, unchanged. Preserved the [entire prior commentary](round-2/commentary/) before preparing the current baseline. [Review](../commentary/review.json) covers all 633 regions, 1,089 units and 28,015 code bytes. [Carry checks and examples](../commentary/progress.md), [refreshed reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json) with SHA-256 90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2. No pending readability ranges. The [Manual singleton](../commentary/source/game.asm#L8691) completes map coverage by user direction. Its original role remains [unresolved](../commentary/uncertainties.md). R1-IRQ25 and R1-DATA25 remain blocked. No leads consumed or produced and no toolkit issues found. Final editorial acceptance pending.

### Round 2 · redirect closure · pass-002

Verified pass-002 in and out, 262,160 of 262,160 bytes classified. The only [assembly change](../commentary/source/game.asm#L8691) from the [prior copy](round-2/commentary/source/game.asm#L8691) is four comment lines around the unchanged one-byte include at physical 114741, fixed PRG 14 at $C025. The user designated it generic Data with Manual provenance. The [handoff](../commentary/uncertainties.md) adds no independent interrupt frame, distinguishing layout or consumer, so the [prior rejection review](redirect/r1-c025/review.md) still applies. Original use and reachability remain unresolved. R1-IRQ25 and R1-DATA25 remain blocked as evidence claims. No [leads](leads.json) added, updated or ready. No new toolkit issues. Final editorial audit and verification pending.

### Round 2 · final editorial acceptance complete · pass-002

Pass-002 unchanged. [Final review](../commentary/progress.md) found no outstanding naming, mechanism or inventory gaps. The [strict audit](../commentary/audit.json) accepted 633 regions and 1,089 units, [verified](../commentary/verification.json) all 262,160 bytes against input SHA-256 90f43a8930eae3889906ce6a5af536b25fda0275e50b6cde2a6a52049c0dd6e2 and refreshed the [reading copy](../commentary/reading-after.asm). Physical 114741 remains user-designated Manual Data with unresolved meaning. R1-IRQ25 and R1-DATA25 remain blocked. No new leads or toolkit issues.

## Round 2 · terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [pass-002 checkpoint](pass-002-verification.json) retains 262,159 evidence-backed bytes and adds one user-authorized Manual Data byte at decimal `[[114741,1]]`. The [unresolved RTI versus data question](redirect/r1-c025/review.md) remains open as a matter of evidence. Neither prior [lead](leads.json) became actionable. The exception establishes no meaning or execution. No additional research was undertaken.

The coordinator validated the store and [portable map](../maps/current.json), reverified the generated checkpoint, and compared all original region records with pass-001. The current map, saved state and frozen commentary inputs agree. All 973 code units partition the 28,015 code bytes. Another 116 reviewed units describe data, text and graphics. The [strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the current assembly and symbol hashes. The [reading copy](../commentary/reading-after.asm) matches expanded source.

[Archive options](../archive-options.json) retain the exception, publication profile, redirect plan and review, and previous commentary handoffs. Only the three superseded instruction copies are marked for omission. All additional Markdown is accounted for. No toolkit issues found. No archive, publication or cleanup performed.
