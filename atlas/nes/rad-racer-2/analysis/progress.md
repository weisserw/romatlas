# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized empty analysis/state.json (131088 bytes, workspace identity). No incoming leads or prior handoffs. Baseline pending. Disk has 21 GiB available, no scratch yet.

Verified raw baseline `maps/baseline.json` (SHA-256 8a33df92584c1b12d4e3beeee9a4ea239487b03f7bf5671fe8dd9f049e6a4f38), generated/baseline matched input. Static vector discovery (entry banks 0,1,6,7) returned 23 instructions before conservative stops. $F2A9 resets stack and PPU, $F68C NMI saves A/X/Y and disables MMC3 IRQ, $C147 IRQ acknowledges and saves registers. Title identifies Rad Racer II. Using sampled aggregate trace windows for performance.

Stage 1 and 8 drove under controller inputs, artificial Stage 5 night, timeout and Stage 8 completion reached. See [captures and aggregate roots](d1/) and [ending](d1/end.png). Candidate graph closed across fixed PRG and bank 5 via 32 command contracts, 5501 instructions / 11364 bytes with no overlapping boundaries. Reviewed remaining ranges against references and record patterns before annotation.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical bank | Code | Noncode | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 5 | 2440 | 5752 | 8192 | 0 | 1902 |
| PRG 6 | 4520 | 3672 | 8192 | 0 | 2347 |
| PRG 7 | 4404 | 3788 | 8192 | 0 | 2833 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 11364 | 119724 | 131088 | 0 | 7082 |

Classification complete for this pass. Editorial completion pending. No incoming leads and no unknown ranges. [Investigation](investigation.md) records bank contracts, data evidence and remaining semantic uncertainty. [Scenarios](scenarios.json) give input routes, snapshots by replay, patches, window budgets and incremental gains. Controller runs reached Stage 1, pause and Stage 8. RAM edits reached practice, timeout and ending. Of 5501 code instructions, 3394 were sampled, covering 6073 bytes naturally and 1009 additional bytes in artificial states. Remaining 4282 code bytes static. All 375 regions have evidence, 70 labels so far.

[pass-001 verification](pass-001-verification.json) confirms byte identity, map SHA-256 e561c6cb277afb5db5de440f6fbebae86cf36b93f377002bc825db8e3a6e9dc9. [Current internal map](state.json) reloaded and validated. [Checkpoint](../maps/pass-001.json) and [source](../generated/pass-001/game.asm) ready for full commentary, especially bank 5 dispatch and fixed bank racing, mapper, rendering and audio paths. Do not infer all commands or stages were executed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · commentary active

Input pass-001. Coordinator confirmed full unique physical coverage, verification and user-facing percentage. No incoming redirect leads.

### Round 1 · commentary handoff

Input and output structural checkpoint pass-001 unchanged. [Commentary](../commentary/progress.md) reviewed 375/375 regions and 237 distinct units, no deferred ranges. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed or issued. [Two static questions](../commentary/uncertainties.md) for redirect concern a bank 6 alias during HUD upload and the bank 3 ending palette. No conflicting code boundary found. Remaining uncertainties include unreferenced lane words and exact overlay artwork. Final editorial audit pending. Scratch 192 KiB, free space 21 GiB.

### Round 1 · redirect active

Input pass-001 and reviewed commentary. Investigate both static questions and any connected or independent promising issues.

### Round 1 · redirect complete

[Redirect r1](redirect/r1/README.md) on pass-001, unchanged. No incoming, new or updated IDs. No structural proposals. All 131088 bytes classified, empty complement. Confirmed HUD alias and ending palette against source, bank views and RAM. All direct and indirect control targets resolve. [New scenarios](scenarios.json) add artificial Stage 8 checkpoint, award and final THE END card with bounded aggregate traces after correcting address parsing and scratch capture names. No natural finish claim. No open actionable boundary question. Scratch 764 KiB, free 21 GiB. Ready for editorial audit and verification.

### Round 1 · final editorial acceptance active

Pass-001, no new leads after r1. Check known issues, naming and mechanisms and audit final commentary.

### Round 1 · final editorial acceptance complete

Input and output pass-001 unchanged, no lead IDs consumed or produced. [Editorial review](../commentary/editorial-audit.md) reconciled the redirect findings and checked names, mechanisms, constants and locations. All source reviewed, no deferred work. [Audit](../commentary/audit.json) passed for 375 regions and 468 unit records, fresh rebuild byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Open meanings](../commentary/uncertainties.md) remain bounded.

## Terminal handoff · round 1 · whole-ROM complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [pass-001 checkpoint](../maps/pass-001.json), [current map](../maps/current.json), internal state and frozen commentary maps agree byte for byte. Store, RPC and portable map validation passed. All 375 contiguous regions have evidence and all code has execution views. Code covers 11364 bytes and noncode 119724. [Redirect](redirect/r1/README.md) resolved the alias and palette questions with no new structural proposals or [ready leads](leads.json). No residual rejection decision is needed. Natural finish and all-path execution are unverified.

The [final audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current source and input hashes. Reading copy checked against source expansion. [Archive options](../archive-options.json) preserve the additional redirect handoff. All other Markdown paths are handled by the toolkit contract, no disposable Markdown found. Game details checked against [release and manual sources](gameplay.md). No archive or publication performed. Scratch 764 KiB, free 21 GiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
