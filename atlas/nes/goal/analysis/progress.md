# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress
Input initialized analysis/state.json. No prior pass or handoff.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (393230 / 393232 bytes classified; 2 bytes unknown).

Two unknowns remain despite the rounded percentage. Counts from the disjoint internal state cover 47519 code, 214634 data, 5 text and 131072 image bytes. All 1438 regions carry structural evidence, 193 have labels. Commentary and editorial review pending. Each row below uses 8 KiB physical banks.

| Physical bank | Code | Data incl. image/text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 6304 | 1887 | 8191 | 1 |
| PRG 01 | 3285 | 4907 | 8192 | 0 |
| PRG 02 | 6821 | 1371 | 8192 | 0 |
| PRG 03 | 1461 | 6731 | 8192 | 0 |
| PRG 04 | 2776 | 5416 | 8192 | 0 |
| PRG 05 | 38 | 8154 | 8192 | 0 |
| PRG 06 | 2498 | 5694 | 8192 | 0 |
| PRG 07 | 38 | 8154 | 8192 | 0 |
| PRG 08 | 3820 | 4372 | 8192 | 0 |
| PRG 09 | 38 | 8154 | 8192 | 0 |
| PRG 10 | 5125 | 3067 | 8192 | 0 |
| PRG 11 | 262 | 7929 | 8191 | 1 |
| PRG 12 | 833 | 7359 | 8192 | 0 |
| PRG 13 | 38 | 8154 | 8192 | 0 |
| PRG 14 | 1533 | 6659 | 8192 | 0 |
| PRG 15 | 38 | 8154 | 8192 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 |
| PRG 17 | 38 | 8154 | 8192 | 0 |
| PRG 18 | 703 | 7489 | 8192 | 0 |
| PRG 19 | 38 | 8154 | 8192 | 0 |
| PRG 20 | 7581 | 611 | 8192 | 0 |
| PRG 21 | 1955 | 6237 | 8192 | 0 |
| PRG 22 | 2106 | 6086 | 8192 | 0 |
| PRG 23 | 38 | 8154 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 38 | 8154 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 38 | 8154 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 38 | 8154 | 8192 | 0 |
| PRG 30 | 0 | 8192 | 8192 | 0 |
| PRG 31 | 38 | 8154 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Verified [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json), including internal map validation, exported map validation and byte-identical reassembly. [Checkpoint map](../maps/pass-001.json) · [local source](../generated/pass-001/game.asm) · [bank-aware graph](r1/graph.py) · [contracts](r1/contracts.txt) · [routes and gains](scenarios.json). Map SHA-256 2ec75dbf59a9b6d4b6290da846efa7bbc7c2497c798cd96ece56c9a376da67b7. No preexisting lead IDs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Observed coverage is a sample of 7475 distinct ROM instruction starts (14888 opcode and operand bytes) among 23488 mapped instructions. Of those starts, 6826 have natural controller evidence. The other 649 starts were sampled only on edited routes. Trace detail intentionally dropped at capacity zero, aggregate drops zero. RAM trampoline execution excluded. Context files retain slot changes. See [gameplay](gameplay.md) for source and local checks.

No redirect leads supplied. The two isolated residuals are physical 0x009AD (page 0 $899D) and 0x16187 (page 5 $E177). Neither has an observed entry or a matching raw little-endian address in PRG. At $899A a JMP skips the $20 before $899E TXA. Reading $20 as a JSR would overlap established instructions and target $488A. A lone non-instruction byte could be a remnant or alignment, but no positive pattern yet. At $E173/$E175 complementary sign branches target $E178 and $E1CC, stranding $60. A return stub versus data remains uncertain. Redirect should compare homologous loops and branch layouts, investigate transformed address references and assess isolated-byte evidence. No further ordinary play is likely to settle either.

## Round 1 · commentary in progress
Input pass-001. No incoming lead IDs. Review all classified source and explain both gaps.

## Round 1 · commentary handoff · pass-001

Current-source commentary complete for all 1,440 regions, with 23,488 instructions and both unknowns explained. [Scope and verification](../commentary/progress.md) · [inventory](../commentary/review.json) · [reading copy](../commentary/reading-after.asm) · [rebuild](../commentary/verification.json). Fresh verification was byte-identical. No classified-source ranges deferred. Editorial audit pending. Classification remains 100.00% rounded (393230 / 393232 bytes classified, 2 unknown). No incoming lead IDs or new ready classification leads. [Two redirect questions](../commentary/uncertainties.md) cover physical 0x009AD between sprite builders and 0x16187 between the exhaustive sign partition and paired team-name writers. Check alternate entry construction and comparable boundaries. Unconfirmed meanings include extension controls, individual cues, some screen roles and trailer fields.

## Round 1 · redirect in progress
Input pass-001 and verified commentary cc826a97. Two gaps described in commentary/uncertainties.md. No ready IDs at entry.

## Round 1 redirect handoff · pass-001 · commentary cc826a97

[Attempt r1-seams](redirect/r1-seams/handoff.md) · [leads](leads.json). Two proposed, zero accepted in redirect. Unchanged 393230 / 393232. R1-SPRITE at 0x009AD proposes generic Static Data by covering-start and stack exclusion. R1-NAMES at 0x16187 proposes Static RTS by matching forward branch layouts and the caller's return contract, with entry unknown. Review together in disassembly. No independent productive avenues left from this source. No toolkit issues found.

## Round 2 · disassembly in progress
Input pass-001, R1-SPRITE and R1-NAMES from r1-seams.

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Independent checks and handoff](r2/handoff.md) · [leads](leads.json) · [checkpoint](pass-002-verification.json) · [map](../maps/pass-002.json) · [source](../generated/pass-002/game.asm). Internal validation, portable validation and byte-identical rebuild passed. All 1,438 earlier annotations preserved. All 1,440 regions carry evidence, 193 labeled. Totals are 47520 code, 214635 data, 5 text and 131072 image bytes. Updated commentary and final editorial audit pending.

R1-SPRITE verified as generic Static Data by overlapping call and stack exclusion at 0x009AD. R1-NAMES verified as Static RTS by ten analogous return positions and the balanced caller at 0x16187. Both confidence 0.95. No new reachability claim. Reused all thirteen [scenarios](scenarios.json) including the tied final and championship. Observed counts remain 7,475 of 23,489 instruction starts (14,888 bytes), 6,826 on natural routes and 649 only on edited routes. No further unknown ranges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Bank | Code | Data including image and text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 6304 | 1888 | 8192 | 0 |
| PRG 01 | 3285 | 4907 | 8192 | 0 |
| PRG 02 | 6821 | 1371 | 8192 | 0 |
| PRG 03 | 1461 | 6731 | 8192 | 0 |
| PRG 04 | 2776 | 5416 | 8192 | 0 |
| PRG 05 | 38 | 8154 | 8192 | 0 |
| PRG 06 | 2498 | 5694 | 8192 | 0 |
| PRG 07 | 38 | 8154 | 8192 | 0 |
| PRG 08 | 3820 | 4372 | 8192 | 0 |
| PRG 09 | 38 | 8154 | 8192 | 0 |
| PRG 10 | 5125 | 3067 | 8192 | 0 |
| PRG 11 | 263 | 7929 | 8192 | 0 |
| PRG 12 | 833 | 7359 | 8192 | 0 |
| PRG 13 | 38 | 8154 | 8192 | 0 |
| PRG 14 | 1533 | 6659 | 8192 | 0 |
| PRG 15 | 38 | 8154 | 8192 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 |
| PRG 17 | 38 | 8154 | 8192 | 0 |
| PRG 18 | 703 | 7489 | 8192 | 0 |
| PRG 19 | 38 | 8154 | 8192 | 0 |
| PRG 20 | 7581 | 611 | 8192 | 0 |
| PRG 21 | 1955 | 6237 | 8192 | 0 |
| PRG 22 | 2106 | 6086 | 8192 | 0 |
| PRG 23 | 38 | 8154 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 38 | 8154 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 38 | 8154 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 38 | 8154 | 8192 | 0 |
| PRG 30 | 0 | 8192 | 8192 | 0 |
| PRG 31 | 38 | 8154 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 · commentary in progress
Input pass-002. Carry pass-001 reviews and revise R1-SPRITE and R1-NAMES dependencies.

## Round 2 · redirect in progress
Input pass-002, verified current commentary. Check the empty complement and any remaining actionable contradictions.

Round 2 commentary handoff before redirect, source 8804f583. [All 1,440 regions and 1,802 units reviewed](../commentary/progress.md), [byte-identical verification](../commentary/verification.json) and refreshed reading copy. R1-SPRITE and R1-NAMES reflected, no new lead IDs.

## Round 2 · redirect complete

[Pass-002 terminal assessment](redirect/r2-complement/handoff.md) on commentary 8804f583. Exact complement empty, no conflicting structural evidence, no new or updated leads. Both prior leads verified. Final editorial and verification gates remain.

## Terminal handoff · whole-ROM classification and editorial review complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) remains current. The internal state and portable map both validated. [Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed with a byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). [Final redirect](redirect/r2-complement/handoff.md) confirmed the empty complement. [Both leads](leads.json) verified, no outstanding IDs. The skipped RTS is static and the isolated sprite byte has no known use. See [interpretation limits](../commentary/uncertainties.md) and the round 2 coverage table above. Sampled execution covers 7,475 of 23,489 instruction starts. No toolkit issues found.

[Archive options](../archive-options.json) preserve both redirect plans and assessments, the second disassembly handoff and prior commentary findings. Only redundant historical instruction copies are marked for omission. No archive or publication performed.
