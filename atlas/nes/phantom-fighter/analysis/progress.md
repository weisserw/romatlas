# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized state without baseline or leads. Output and verification pending.

## Round 1 · disassembly pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

31875 code and 230285 non-code bytes. All 878 regions have structural evidence. 67 labels. Execution samples cover 5129 unique physical opcodes (10221 bytes including operands) across controller and artificial routes. No aggregate drops. See [scenario ledger](scenarios.json) and [gameplay](gameplay.md). No incoming leads. Map validation OK. Raw baseline and [checkpoint](../generated/pass-001) both verified byte-identical. [Exact map](../maps/pass-001.json) SHA256 1266c6e5409056ffd351202a5e6bee3098d5b3484e4da194e49be558e28e9648. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Classification complete at this pass, commentary and independent editorial review pending. See [investigation](investigation.md) for boundaries and uncertainties.

8 KiB PRG | Code | Non-code | Unknown
---|---:|---:|---:
header | 0 | 16 | 0
0 | 0 | 8192 | 0
1 | 4540 | 3652 | 0
2 | 0 | 8192 | 0
3 | 46 | 8146 | 0
4 | 3930 | 4262 | 0
5 | 46 | 8146 | 0
6 | 0 | 8192 | 0
7 | 46 | 8146 | 0
8 | 956 | 7236 | 0
9 | 696 | 7496 | 0
10 | 0 | 8192 | 0
11 | 46 | 8146 | 0
12 | 0 | 8192 | 0
13 | 46 | 8146 | 0
14 | 0 | 8192 | 0
15 | 294 | 7898 | 0
16 | 0 | 8192 | 0
17 | 46 | 8146 | 0
18 | 0 | 8192 | 0
19 | 46 | 8146 | 0
20 | 0 | 8192 | 0
21 | 46 | 8146 | 0
22 | 0 | 8192 | 0
23 | 46 | 8146 | 0
24 | 0 | 8192 | 0
25 | 46 | 8146 | 0
26 | 1954 | 6238 | 0
27 | 2433 | 5759 | 0
28 | 1337 | 6855 | 0
29 | 46 | 8146 | 0
30 | 8022 | 170 | 0
31 | 7207 | 985 | 0

## Round 1 · commentary active

Input pass-001, verified. Disassembly produced no lead IDs. Readability and review pending.

## Round 1 · commentary handoff

Reviewed the full pass-001 source. See [progress](../commentary/progress.md), [limitations](../commentary/uncertainties.md), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All 878 entries have review metadata. Fresh verify passed byte-identically and read succeeded. Structural count remains 31,875 code and 230,285 non-code bytes with zero unknown. No new lead IDs. No toolkit issues found in [report](toolkit-issues.md). Final editorial acceptance pending.

Round 1 commentary follow-up reviewed branch effects and common joins across all banks. The revision passed byte-identical verification and the reading copy and review locations were refreshed. No change to classification, structural leads or toolkit findings.

## Round 1 · redirect active

Input pass-001, commentary verified after branch corrections. No incoming leads. Check structural premises against the full classification, including coverage of generic ranges, indirect dispatch and bank aliases. Editorial acceptance to follow.

## Round 1 · redirect handoff

[Attempt r1-closure](redirect/r1-closure/notes.md), verified pass-001 unchanged. Internal 31,875 code, 230,285 non-code, zero unknown. All mapped instruction starts checked against views, indirect tables and historical trace aliases checked, additional [credits scenario](scenarios.json) reached terminal hold artificially with 770 matching physical opcode starts. No new or updated lead IDs, zero proposed or accepted bytes. Remaining limitations in [handoff](investigation.md). No toolkit issues found in [report](toolkit-issues.md). Final editorial review pending.

## Final editorial handoff

Unchanged pass-001, zero unknown. [Commentary audit](../commentary/audit.json) passed all 878 regions and 1,056 units. [Editorial notes](../commentary/editorial-audit.md) include the finale data review and corrected CPU pointer aliases. Fresh verify passed byte-identically and read refreshed the local reading copy. No remaining source ranges, new leads or structural changes. No toolkit issues found in [report](toolkit-issues.md).

## Round 1 · terminal handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. Both configured store and map validators returned ok. Internal map, stock map, pass-001 and the frozen commentary inputs match. Reviewed units cover all code bytes. The current [reading copy](../commentary/reading-after.asm) matches the source. The final [verification](../commentary/verification.json) and rebuilt image match the source and original input hashes respectively. Reachability and exact internal layouts remain qualified in [uncertainties](../commentary/uncertainties.md). [Redirect](redirect/r1-closure/notes.md) left no ready [leads](leads.json). No toolkit issues found. All 11 Markdown paths accounted for under the document contract, including the additional redirect handoff selected in [archive options](../archive-options.json). No archive or publication performed.
