# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly
Restored initialized empty state. Inspect and baseline verified byte-identical per baseline-verification.json. NES Open Tournament Golf, MMC1, NTSC debugger. Evidence collection started from vectors and controller routes.

## Pass 001 results

ROM classification: 64.22% (168347 / 262160 bytes classified; 93813 bytes unknown).

Incomplete. Code 19896, data 148451 including header, 1929 regions with evidence. 9425 observed instruction bytes across 4526 physical opcode starts including artificial state. Execution not exhaustive.

8 KiB physical bank | code | data | unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 0 | 8192 | 0
1 | 7 | 8185 | 0
2 | 0 | 8192 | 0
3 | 7 | 8185 | 0
4 | 0 | 8192 | 0
5 | 1181 | 5427 | 1584
6 | 0 | 8192 | 0
7 | 244 | 7745 | 203
8 | 0 | 8192 | 0
9 | 109 | 8083 | 0
10 | 0 | 8192 | 0
11 | 135 | 7836 | 221
12 | 0 | 8192 | 0
13 | 7 | 8185 | 0
14 | 0 | 8192 | 0
15 | 7 | 8185 | 0
16 | 394 | 816 | 6982
17 | 7 | 780 | 7405
18 | 673 | 10 | 7509
19 | 1016 | 73 | 7103
20 | 0 | 8003 | 189
21 | 7 | 8185 | 0
22 | 1456 | 138 | 6598
23 | 200 | 107 | 7885
24 | 1353 | 129 | 6710
25 | 1129 | 190 | 6873
26 | 2492 | 205 | 5495
27 | 1099 | 231 | 6862
28 | 2752 | 0 | 5440
29 | 597 | 2161 | 5434
30 | 2590 | 21 | 5581
31 | 2434 | 19 | 5739

[Unknown physical intervals, end exclusive](unknown1.json). [Pass verification](pass-001-verification.json) confirmed byte identity, map SHA256 80663aac09b9283a37a186912e8ade8e4a2ab29914824e32eb4515304d3ac0ce. No incoming lead IDs. See [scenarios](scenarios.json), [investigation](investigation.md) and [toolkit issues](toolkit-issues.md), no toolkit issues found.

Pass 001 handoff. Boot vectors, Stroke swing, US and both overseas courses including 18th holes, forced US tournament scorecard, award and return to title. See [evidence and limits](investigation.md) for P1-A through P1-C, research questions only. Primary next task is commentary on generated/pass-001. The map covers four inline formats and decoded compressed stream lists. Header and unsupported semantics separated from unknown gaps. State saved and exported to maps/current.json. No full source readability review yet. Free space 22 GiB, scratch about 200 KiB.

## Round 1 commentary to redirect

Pass 001 current-source review complete. [Commentary progress](../commentary/progress.md) covers 19,896 code and 148,451 data bytes with boundary notes on 469 unknowns. Verified byte-identical after editing and refreshed reading-after.asm. No classified commentary backlog. Classification still 64.22%, 93,813 bytes unresolved. Final editorial audit pending.

Carry P1-A through P1-C and [C1-A and C1-B](../commentary/uncertainties.md) into redirect. C1-A distinguishes zero and FF inline dispatch from inclusive range translation. C1-B tests stacked pointer contracts for palette and clipping data. Preserve pass 001 commentary against the frozen map and state for future carry. No map or state changes during commentary. Free space 22 GiB and scratch 200 KiB.

## Round 1 redirect to disassembly

Pass-001 map 80663aac09b9283a37a186912e8ade8e4a2ab29914824e32eb4515304d3ac0ce unchanged. 168347 classified (64.22%), 93813 unknown across 469 intervals. No new classifications. [Ledger](redirect/r1/ledger.json) gives exact internal complement, adjacent IDs, context and candidate partition. [Report](redirect/r1/report.md) and [leads](leads.json) supply one batch R1-code 34563, R1-inline 1335, R1-assets 8781 and R1-data 49134. All proposed Static, independent review needed, especially isolated helpers and mapper write seams. Use PYTHONPATH=analysis python3 analysis/redirect/r1/pack.py on input only. Validate code before surrounding generic data. No uncovered interval outside proposal. [Scenarios](scenarios.json) include natural Match concession, artificial putt, staff sequence and Thanks. Additional prize permutations repeat script mechanics. Disk free 22 GiB, scratch 212 KiB. Readability and final verification gates remain.

## Pass 002 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

54459 code and 207701 non-code including 248 Text bytes and header. 3085 regions. Verified R1-code +34563, R1-inline +1335, R1-assets +8781, R1-data +49134. All Static. Execution claim unchanged at 9425 observed instruction bytes including artificial scenarios. Preserved all 1929 existing regions. Reused [routes](scenarios.json) including all three courses, Match concession, tournament finish, putt, staff and Thanks. No remaining structural gap for additional play. No fresh state edits.

Physical 8 KiB bank | code | non-code | unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 0 | 8192 | 0
1 | 7 | 8185 | 0
2 | 0 | 8192 | 0
3 | 7 | 8185 | 0
4 | 0 | 8192 | 0
5 | 2280 | 5912 | 0
6 | 0 | 8192 | 0
7 | 389 | 7803 | 0
8 | 0 | 8192 | 0
9 | 109 | 8083 | 0
10 | 0 | 8192 | 0
11 | 252 | 7940 | 0
12 | 0 | 8192 | 0
13 | 7 | 8185 | 0
14 | 0 | 8192 | 0
15 | 7 | 8185 | 0
16 | 471 | 7721 | 0
17 | 7 | 8185 | 0
18 | 4896 | 3296 | 0
19 | 5405 | 2787 | 0
20 | 176 | 8016 | 0
21 | 7 | 8185 | 0
22 | 4548 | 3644 | 0
23 | 533 | 7659 | 0
24 | 4942 | 3250 | 0
25 | 4170 | 4022 | 0
26 | 5713 | 2479 | 0
27 | 6361 | 1831 | 0
28 | 2854 | 5338 | 0
29 | 3054 | 5138 | 0
30 | 3682 | 4510 | 0
31 | 4582 | 3610 | 0

[Verified checkpoint](pass-002-verification.json) byte-identical, map SHA256 50fb3e90d43836031a13c12a097cd75dfa22714ae1db58b6fb17cc82f728477e. RPC load, annotate, validate, save and export succeeded. [Independent checks](audit2.py) on [pass 001 state](pass-001-state.json) and [redirect ledger](redirect/r1/ledger.json), [lead outcomes](leads.json) and [investigation](investigation.md). [Toolkit issues](toolkit-issues.md), no toolkit issues found. Disk free 22 GiB, scratch 212 KiB. Handoff to full commentary on generated/pass-002. Preserve pass 001 reading history. Final editorial audit and fresh verification pending.

## Round 2 commentary to redirect

Pass 002 unchanged, no lead edits. R1-code, R1-inline, R1-assets and R1-data incorporated. [Current handoff](../commentary/progress.md) records all 3,085 regions and 2,942 units reviewed, source ade8e22a60c70f8427384c1bb075a7660278652b96f1115bfc041db912aae9d3 verified byte-identical, reading refreshed. [Uncertainties](../commentary/uncertainties.md) for redirect. Prior commentary preserved under round-1. Editorial audit pending. Coordinator identified [NES-001](toolkit-issues.md), a confirmed missing-address debugger validation bug in the failed put setup. Snapshot restored and route corrected. No blocker.

## Redirect 002 to editorial

[Pass 002 checkpoint and empty complement](redirect/r2/ledger.json). All R1 outcomes preserved, [no new leads](leads.json). Zero proposed, newly accepted or unknown. [Investigation and editorial notes](redirect/r2/report.md) cover the controller route to staff, reward script boundaries, palette names and limits of static entry inference. Full boot trace timed out. Restricted trace plus frame confirmed [natural staff introduction](scenarios.json). No map or source edits. Editorial and fresh verification remain.

## Round 2 terminal handoff — whole ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass 002](pass-002-verification.json) remains current. Independent coverage check found contiguous, nonoverlapping intervals with evidence for 54,459 code bytes, 207,453 other data bytes including header and 248 text bytes. Code provenance comprises 9,425 Observed including artificial scenarios and 45,034 Static. Both store and map validation passed. Current map, internal store, frozen commentary inputs and pass-002 map share SHA256 50fb3e90d43836031a13c12a097cd75dfa22714ae1db58b6fb17cc82f728477e. All four [leads](leads.json) verified. [Redirect 002](redirect/r2/report.md) produced none. No outstanding structural rejection or pending review.

[Editorial acceptance](../commentary/editorial-audit.md) incorporated the staff shortcut, reward script limits, corrected palette destinations and helper contracts. [Audit](../commentary/audit.json) passed for all 3,085 regions and 2,942 units. Code review covers 54,459 bytes exactly. [Byte-identical verification](../commentary/verification.json) matches the original input and current [assembly](../commentary/source/game.asm). [Reading copy](../commentary/reading-after.asm) independently matched source expansion. [Remaining uncertainties](../commentary/uncertainties.md) include natural reachability and precise field meanings. [Scenarios](scenarios.json) separate controller input from artificial visits. [Toolkit report](toolkit-issues.md) has one confirmed validation bug NES-001, no blocker.

[Archive options](../archive-options.json) account for all 18 Markdown files under the archive selection rules. Five additional investigation and handoff documents selected. Three superseded copies of phase instructions excluded. Public game description checked against [gameplay research](gameplay.md). Disk free 22 GiB, scratch 216 KiB. Local handoff only. No archive, publication or cleanup performed.
