# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized workspace without a baseline or prior leads.

## Round 1 disassembly handoff — incomplete

Baseline [verified](baseline-verification.json) once. [Checkpoint pass-001](pass-001-verification.json) passed map.validate and byte-identical assembly reconstruction. [Map](../maps/pass-001.json), [current state](state.json), [source](../generated/pass-001/game.asm), [investigation](investigation.md), [gameplay](gameplay.md), [scenario evidence and gains](scenarios.json). No prior leads. Static vector, paired dispatch, routine and record evidence combined with sampled gameplay, with artificial cases identified separately. Start and movement reached opponents and password entry. Area edits reached shops, Benny, school and Simon. Direct ending flag reached closing narration. No natural ending claimed. One confirmed controller request documentation/API mismatch, no blocker or other findings in [toolkit issues](toolkit-issues.md). Commentary and editorial review pending. Redirect should resolve the conditional BRK versus padding question at $10382, see investigation. Rounded percentage does not imply completion.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

1214 annotated regions with evidence. 48738 code bytes including 17026 observed instruction bytes at 8226 distinct ROM PCs, 213421 non-code bytes. Unknown 0x10382.

| Physical bank | Code | Data | Classified | Unknown | Observed bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 686 | 7506 | 8192 | 0 | 639 |
| PRG 2 | 1010 | 7182 | 8192 | 0 | 516 |
| PRG 3 | 5593 | 2599 | 8192 | 0 | 639 |
| PRG 4 | 4436 | 3756 | 8192 | 0 | 1244 |
| PRG 5 | 3721 | 4471 | 8192 | 0 | 388 |
| PRG 6 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 7 | 465 | 7727 | 8192 | 0 | 0 |
| PRG 8 | 3391 | 4800 | 8191 | 1 | 929 |
| PRG 9 | 3292 | 4900 | 8192 | 0 | 1217 |
| PRG 10 | 1850 | 6342 | 8192 | 0 | 1439 |
| PRG 11 | 986 | 7206 | 8192 | 0 | 62 |
| PRG 12 | 4413 | 3779 | 8192 | 0 | 1419 |
| PRG 13 | 5550 | 2642 | 8192 | 0 | 1417 |
| PRG 14 | 6878 | 1314 | 8192 | 0 | 3944 |
| PRG 15 | 6467 | 1725 | 8192 | 0 | 3173 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |

## Round 1 — commentary in progress

Input pass-001, verified map 90d32274. Coordinator checked unique classified bytes and reported the rounded percentage with one unknown.

Round 1 [commentary handoff](../commentary/progress.md) on unchanged pass-001 reviewed 1,214 classified regions plus the gap, 1,108 named units. [Rebuild](../commentary/verification.json) byte-identical and reading copy refreshed. No lead IDs consumed or produced. Editorial acceptance reserved.

## Round 1 — redirect in progress

Input pass-001 and [uncertainties](../commentary/uncertainties.md). Investigate $10382 and related questions.

## Round 1 redirect handoff

Unchanged pass-001, 262159/262160 classified, 48738 code and 213421 non-code. [Exact complement](redirect/r1-width/audit.log) is $10382. [R1-width-brk](leads.json) ready for disassembly, one proposed code byte and none accepted in redirect. [Handoff](redirect/r1-width/handoff.md) resolves the mid-instruction return via BIT and a natural null pointer plus one artificial width edit. [Scenarios](scenarios.json) also add the terminal credits frame via page edits. No new findings beyond [NES-01](toolkit-issues.md), buttons array workaround used. Prior pass verification stands. Revalidate and rebuild after any map change.

## Round 2 — disassembly in progress

Input pass-001, ready R1-width-brk from redirect-001.

## Round 2 disassembly handoff — structural classification complete

[Pass-002 verification](pass-002-verification.json) confirms byte-identical reconstruction. Internal validation and checkpoint validation passed. [State](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-002.json) share SHA-256 e7709bb1bd8e496deda4a872f2356caec43af313e004fb158e04c6cd06277f69. [Generated source](../generated/pass-002/game.asm) awaits current commentary and editorial review.

[R1-width-brk](leads.json) verified as region 1215, file $10382 in PRG 8, CPU $8372 [8,9,14,15]. [Investigation](investigation.md) and [checks](pass2/guard.log) confirm the one-byte guard and alternate BIT return. Replace UnresolvedWidthGuard with BreakOnWidthSentinel and explain the overlapping return without changing the ordinary LDA and STA. Only the artificial $01=$FF trial demonstrated the trap. Reused [scenarios](scenarios.json) including the artificial terminal credits shortcut. No natural win or sentinel claimed. Observed counts cover mapped instruction bytes across ordinary and artificial samples, counting the overlap once. No new [toolkit issues](toolkit-issues.md), NES-01 remains documented.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

1215 annotated regions. 48739 code bytes including 17027 bytes mapped as Observed, 213421 non-code bytes.

| Physical bank | Code | Data | Classified | Unknown | Observed bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 686 | 7506 | 8192 | 0 | 639 |
| PRG 2 | 1010 | 7182 | 8192 | 0 | 516 |
| PRG 3 | 5593 | 2599 | 8192 | 0 | 639 |
| PRG 4 | 4436 | 3756 | 8192 | 0 | 1244 |
| PRG 5 | 3721 | 4471 | 8192 | 0 | 388 |
| PRG 6 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 7 | 465 | 7727 | 8192 | 0 | 0 |
| PRG 8 | 3392 | 4800 | 8192 | 0 | 930 |
| PRG 9 | 3292 | 4900 | 8192 | 0 | 1217 |
| PRG 10 | 1850 | 6342 | 8192 | 0 | 1439 |
| PRG 11 | 986 | 7206 | 8192 | 0 | 62 |
| PRG 12 | 4413 | 3779 | 8192 | 0 | 1419 |
| PRG 13 | 5550 | 2642 | 8192 | 0 | 1417 |
| PRG 14 | 6878 | 1314 | 8192 | 0 | 3944 |
| PRG 15 | 6467 | 1725 | 8192 | 0 | 3173 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |

## Round 2 — commentary in progress

Input pass-002, verified complete physical coverage. R1-width-brk accepted.

Round 2 [commentary](../commentary/progress.md) completed on unchanged pass-002. All 1,215 regions reviewed. [Rebuild](../commentary/verification.json) byte-identical with updated BRK and secondary return path. No additional leads.

## Round 2 — redirect in progress

Input pass-002 and current commentary. Check for remaining conflicts and useful leads.

## Round 2 — redirect complete

[Pass-002 conflict review and exact ledger](redirect/r2-context/handoff.md) · [leads](leads.json). No new or updated leads. 262,160 classified, zero unknown, zero proposed or accepted during redirect. Canonical spans and supported transfer contexts match the map. Shop stride and conditional resistance overread require no reclassification. No new [toolkit issues](toolkit-issues.md), one confirmed nonblocking documentation/API bug. Final editorial audit and verification pending.

## Round 2 — final editorial acceptance in progress

Input pass-002 and redirect-002. No ready leads.

## Round 2 — terminal handoff, whole ROM classified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is final. The coordinator confirmed the physical partition and evidence fields, current and frozen map identity, and successful store and map validation using the configured binary. The [editorial review](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) cover 1,215 regions, 1,705 unit records and the byte-identical annotated rebuild. Source digests and [reading copy](../commentary/reading-after.asm) checked. [Redirect 002](redirect/r2-context/handoff.md) closed with no open [lead](leads.json) or rejected residual.

48,739 code and 213,421 non-code bytes. Only 17,027 code bytes were mapped Observed, including artificial execution. [Scenarios](scenarios.json) distinguish ordinary play from edited late-game, BRK and credits paths. Natural trap selection and a normal victory remain unverified. See [interpretation limits](../commentary/uncertainties.md) and [NES-01](toolkit-issues.md) for the one confirmed controller API mismatch, worked around with complete button arrays.

[Archive options](../archive-options.json) preserve both count ledgers, redirect plans and conclusions, and earlier commentary handoffs. Only three superseded instruction copies are listed for omission. All 21 Markdown paths checked against the toolkit selection rules. The NES title and release description use the [gameplay research](gameplay.md). No archive, cleanup or publication performed. Disk check showed 21 GiB free and 8.7 MiB scratch.
