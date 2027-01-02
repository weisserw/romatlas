# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no prior checkpoint or leads. Baseline pending.

### Pass 001 — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Of 262156 classified bytes, 40136 are code and 222020 data including the header, text and CHR images. 534 regions have evidence. This is structural coverage only. Contextual aggregates identify 12887 distinct instruction bytes across 5990 instruction starts, including 9032 bytes in unedited scenarios. No trace aggregate overflow. Capacity zero intentionally discarded details. A 200-frame continuous trace hit a 60 s timeout, discarded before the bounded route windows. No incoming leads.

| 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 3622 | 4570 | 8192 | 0 |
| 1 | 6993 | 1198 | 8191 | 1 |
| 2 | 5901 | 2291 | 8192 | 0 |
| 3 | 4629 | 3563 | 8192 | 0 |
| 4 | 2034 | 6158 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 488 | 7704 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 4573 | 3619 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 690 | 7502 | 8192 | 0 |
| 14 | 6915 | 1274 | 8189 | 3 |
| 15 | 4291 | 3901 | 8192 | 0 |

Each CHR bank 0–15 has 8192 data bytes and zero unknown. Header 16 data bytes. The only unknowns are file $03DE2 (bank 1 $BDD2) and $1C208–$1C20A (bank 14 $C1F8–$C1FA).

[Baseline](baseline-verification.json) and [pass-001 checkpoint](pass-001-verification.json) both rebuilt byte-identically. Internal validation succeeded. [Exact map](../maps/pass-001.json) SHA-256 944330b90a7967ac83b52e2767df545a500a821fbd3d4d70ccc356aabdd33dfe. [Source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) has one confirmed documentation/input mismatch NES-001, worked around with button lists. No blockers.

[Scenario checklist](scenarios.json) records exact inputs, releases, frame budgets, patches, aggregate coverage gains and snapshot paths. Natural title, attract, Start and first fight added 9032 instruction bytes. Patched transition visits added 3855 more, including chase, interiors, industrial and steel mill gameplay and the mission report. Ending patch $CF=03, $A1=0E from late5.snap selects the $B809 exit. See [gameplay](gameplay.md) for the tested route. Branch traces are stored as contextual roots with capacity-zero detail, not continuous event logs.

[Investigation](investigation.md) records bank and inline-data contracts, overlap handling, negative evidence and the two questions for redirect. [Instruction ledger](d1/flow.tsv) includes all primary and 40 alternate instruction starts. Next phase is current-source commentary. The verified rebuild does not establish script selection, natural boss defeat, editorial review or hardware fidelity.

## Round 1 — commentary active

Input pass-001. No lead IDs consumed or produced in disassembly. Full current-source review pending.

Commentary batch 1 covers the fixed pair. Byte-identical verification passed. See [commentary progress](../commentary/progress.md) for pending scope. Classification, input scenarios and four unknown bytes unchanged.
Commentary batch 2 reviewed actor pair 0/1 including the isolated return ambiguity. Rebuild exact. Same map and evidence.
Commentary batch 3 reviewed header and banks 2–7. Exact rebuild, same structural scope.
Commentary batch 4 reviewed PRG 8–13 and CHR data. Exact rebuild after resolving a naming conflict. Cross-source readability checks pending.

### Round 1 commentary handoff

Pass-001 unchanged. Complete current-source readability across 40,136 code and 222,020 data bytes, with explanatory notes for the four unclassified bytes. No lead IDs consumed or produced. [Full review and representative source locations](../commentary/progress.md), [inventory](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/verification.json). No added gameplay claims or toolkit findings. NES-001 remains in [toolkit issues](toolkit-issues.md). Final editorial audit pending. Redirect should pursue the possible single return at $03DE2 and three-byte timing gap starting $1C208 using the existing [uncertainty notes](../commentary/uncertainties.md).

Coordinator checked the reading copy. The display interpreter distinguishes literal, indexed length and terminal tag paths with separate frame budgets. Local sprite clipping shows signed page tests and how rejected records preserve the output slot. Directory expansion explains row skew, half tiles and cursor wrap. No outstanding readability defect in these samples.

## Round 1 — redirect active

Pass-001 and reviewed source 812781463cb06253b4f242f23477d0479df47bf6ec0ca1d931e670bb9cd8213d. No incoming lead IDs. Investigate both gaps and review gameplay frontier.

### Round 1 redirect handoff

Pass-001 unchanged. [Comparison, exact complement and rival explanations](redirect/r1-contracts/review.md) support [ready proposals](leads.json) R1-actor-return ($03DE2) and R1-irq-gap ($1C208–$1C20A) for independent review. Four proposed, zero accepted in redirect. 262,156 classified, four still unknown. The first uses a matching actor termination template and stack contract. The second uses vector and stack exclusion in addition to the uniform run. [Ending extension](gameplay.md) reached THE END and returned to title under RAM edits. No new toolkit findings beyond [NES-001](toolkit-issues.md). No change to verification or editorial gates.

## Round 2 — disassembly active

Pass-001, R1-actor-return and R1-irq-gap for independent assessment. Gameplay through terminal panel already recorded.

### Pass 002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. Internal regions sorted without gaps or overlaps, 536/536 with evidence, 40137 code and 222023 data. All 534 previous records unchanged. Each of CHR 0–15 contains 8192 data bytes and zero unknown, plus the separate 16-byte classified header.

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 3622 | 4570 | 8192 | 0 |
| 1 | 6994 | 1198 | 8192 | 0 |
| 2 | 5901 | 2291 | 8192 | 0 |
| 3 | 4629 | 3563 | 8192 | 0 |
| 4 | 2034 | 6158 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 488 | 7704 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 4573 | 3619 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 690 | 7502 | 8192 | 0 |
| 14 | 6915 | 1277 | 8192 | 0 |
| 15 | 4291 | 3901 | 8192 | 0 |

Verified both [leads](leads.json) as Static after [independent checks](d2/check.py) and [results](d2/results) against [redirect evidence](redirect/r1-contracts/review.md). R1-actor-return adds one detached RTS at $03DE2. R1-irq-gap adds generic data at $1C208–$1C20A. See [investigation](investigation.md#pass-002). No further structural gaps or connected paths pending. Neither lead establishes execution. Reused [broad gameplay](scenarios.json) through the artificially reached ending and title. Unique instruction bytes across pass-001 and the three redirect windows total 13156, including 9032 from unedited scenarios. No extra runtime edits or replay.

[RPC changes](d2/apply.py) loaded pass-001 state, annotated, validated, saved and exported. [Checkpoint](../maps/pass-002.json) SHA-256 94f5949ff3af40fa3657dc2c5ccedf7fadbec5afeb54cacb423caf15c4204c0d. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) retains one confirmed nonblocking input bug NES-001, worked around by full button lists. No new findings. Handoff to full current-source commentary and final editorial audit. Preserve uncertainty about actor entry, IRQ gap purpose and natural victory.

## Round 2 — commentary active

Input pass-002. Update the two changed ranges and dependencies, preserving prior commentary.

Round 2 commentary handoff on unchanged pass-002. No lead IDs consumed or produced. [Review](../commentary/progress.md) carried and updated for all 536 regions, 1765 units. [Verification](../commentary/verification.json) exact after OAM field repairs. Coordinator checked the updated actor exit, IRQ split return stack and row attribute masks alongside the earlier algorithm samples. Direct OAM offsets now name the correct fields in both affected paths.

## Round 2 — redirect active

Input pass-002 with zero unknown and verified source 2ddcfb21cc548f512657e7a49ca641cd17f677726e86d23fa4e392fb759a407c. Review any contradictory evidence or remaining supported leads.

Round 2 redirect complete on pass-002. [Cross-check and handoff](redirect/r2-crosscheck/review.md) confirms exact empty complement, 40,137 code and 222,023 data. Both prior leads verified Static. No new proposals, acceptances or [lead updates](leads.json). Fixed and same-slot transfers, bank directory and story setup selectors reveal no conflicting entry. Reused patched ending through title. Natural victory and separate credits remain unverified. [NES-001](toolkit-issues.md) remains nonblocking, no new issues. Return to coordinator for final editorial review and verification.

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification complete. The internal intervals partition the image with 40,137 code and 222,023 data bytes. [Pass-002](../maps/pass-002.json) matches the exported map and frozen commentary baseline. Internal state matches the frozen store. Both validators passed. [Checkpoint verification](pass-002-verification.json) and [final annotated rebuild](../commentary/verification.json) match the original SHA-256. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 536 regions and 1,765 units. [Reading copy](../commentary/reading-after.asm) checked against [source](../commentary/source/game.asm).

[Leads](leads.json) R1-actor-return and R1-irq-gap verified Static, no remaining ready leads. [Final redirect](redirect/r2-crosscheck/review.md) and [uncertainties](../commentary/uncertainties.md) preserve limits on entry, fill and interpretation. [Scenarios](scenarios.json) cover 13,156 instruction bytes, 9,032 from unedited runs. Later stages and ending used edits. Natural victory and separate credits remain unverified. One confirmed nonblocking input issue [NES-001](toolkit-issues.md).

[Archive options](../archive-options.json) preserve both redirect handoffs, the first plan and prior commentary progress and uncertainties. Only three superseded instruction copies are explicitly omitted. Checked all 18 Markdown paths against the selection contract and validated the NES profile. No archive, cleanup or publication performed. At handoff 19 GiB free and scratch 12 MiB.
