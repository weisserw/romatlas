# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress
Initialized workspace input, no prior checkpoint or leads. Baseline pending.

## Round 1 • pass-001 • incomplete
ROM classification: 67.16% (176073 / 262160 bytes classified; 86087 bytes unknown).

Code 34833, data including header and images 141240. 290 Static regions with evidence, no Observed or original execution coverage. Commentary pending. Baseline and [pass-001](pass-001-verification.json) byte-identical. map.validate OK, state.json and ../maps/current.json exported. Exact physical unknown ranges in [pass1/gaps.txt](pass1/gaps.txt). No incoming lead IDs.

[Toolkit issues](toolkit-issues.md) records two missing features. NES-01 blocks original execution, NES-02 silent empty inputs resolved by controller arrays. [Scenarios](scenarios.json) and [gameplay](gameplay.md) distinguish analogue P2 start and forced event visits. [pass1](pass1/) contains captures, run summaries and static checks. Trace detail deliberately dropped at capacity zero, no aggregate drops reported, no step budget failures. No claim of feature parity.

Physical 8 KiB banks, exclusive of 16 classified header bytes.

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
0 | 2253 | 476 | 2729 | 5463
1 | 2912 | 0 | 2912 | 5280
2 | 2747 | 0 | 2747 | 5445
3 | 1433 | 6 | 1439 | 6753
4 | 2404 | 185 | 2589 | 5603
5 | 3084 | 0 | 3084 | 5108
6 | 3119 | 0 | 3119 | 5073
7 | 4961 | 6 | 4967 | 3225
8 | 2432 | 0 | 2432 | 5760
9 | 356 | 0 | 356 | 7836
10 | 0 | 0 | 0 | 8192
11 | 1680 | 6 | 1686 | 6506
12 | 0 | 8192 | 8192 | 0
13 | 0 | 8192 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 0 | 8192 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 0 | 8192 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 89 | 7952 | 8041 | 151
20 | 0 | 8192 | 8192 | 0
21 | 0 | 8192 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 0 | 8192 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 247 | 7862 | 8109 | 83
26 | 167 | 1990 | 2157 | 6035
27 | 107 | 7876 | 7983 | 209
28 | 0 | 8192 | 8192 | 0
29 | 0 | 8192 | 8192 | 0
30 | 5474 | 0 | 5474 | 2718
31 | 1368 | 177 | 1545 | 6647

Next investigate competition screen records, Mario dispatch and racing bank changes. See investigation.md and p1.py.

Round 1 commentary in progress, input pass-001, no incoming lead IDs.

### Round 1 commentary · pass-001
Current-source review complete for 34,833 code and 141,240 data bytes. 86,087 unknown bytes retained, no structural or scenario changes. [Progress](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [redirect questions](../commentary/uncertainties.md). Exact rebuild passed. Final editorial acceptance pending. Existing missing features NES-01 and NES-02 unchanged.

### Round 1 redirect in progress
Input pass-001 and verified commentary. No lead IDs yet.

### Round 1 redirect complete · pass-001
Ready R1-S/M/B/R/X in leads.json. [Research and recipes](redirect/r1/handoff.md), [exact residual ledger](redirect/r1/ledger.tsv), [candidates](redirect/r1/candidates.tsv). Static proposals for 16,671 code and 52,937 data bytes plus up to 15,751 mirror bytes. No changes to map, verified counts or 86,087 unknown. Review all as candidates. Analogue transition tests and captures in scenarios.json. No new toolkit findings.

### Round 2 disassembly in progress
Input pass-001, consuming R1-S/M/B/R/X. Preserve frozen round 1 commentary.

## Round 2 · pass-002 · incomplete
ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

62726 code, 199419 data including 16 header bytes. 889 Static regions with evidence. Unknown physical bytes in hex
0600F 06C89 0700F 07211 081B6 153AA 153AB 15D0E 15D0F 27811 3C250 3C30A 3CAE2 3CF0E 3FF36

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
0 | 2417 | 5775 | 8192 | 0
1 | 4200 | 3992 | 8192 | 0
2 | 7541 | 650 | 8191 | 1
3 | 4166 | 4023 | 8189 | 3
4 | 5339 | 2852 | 8191 | 1
5 | 4200 | 3992 | 8192 | 0
6 | 7542 | 650 | 8192 | 0
7 | 5523 | 2669 | 8192 | 0
8 | 5194 | 2998 | 8192 | 0
9 | 1902 | 6290 | 8192 | 0
10 | 2361 | 5827 | 8188 | 4
11 | 2326 | 5866 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 0 | 8192 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 0 | 8192 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 0 | 8192 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 135 | 8056 | 8191 | 1
20 | 0 | 8192 | 8192 | 0
21 | 0 | 8192 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 0 | 8192 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 330 | 7862 | 8192 | 0
26 | 595 | 7597 | 8192 | 0
27 | 314 | 7878 | 8192 | 0
28 | 0 | 8192 | 8192 | 0
29 | 0 | 8192 | 8192 | 0
30 | 6434 | 1754 | 8188 | 4
31 | 2207 | 5984 | 8191 | 1

All five leads verified with bounded corrections. R1-S +9652, M +19008, B +25832, R +15837, X +15743. [Evidence and exact residuals](pass2/handoff.md), [lead history](leads.json). Corrected P1 racing lookup start 3C217 and BFB1 alternate decoding. No original execution coverage. Reused [analogue routes](scenarios.json), no new gameplay or edits to ROM. [Toolkit issues](toolkit-issues.md) NES-01 and NES-02 unchanged. map.validate OK, state saved, maps/current.json exported. [Verified pass-002](pass-002-verification.json) byte-identical. Commentary and redirect pending.

### Round 2 commentary in progress
Input pass-002 after verification of R1-S/M/B/R/X. Carry forward unaffected review.

### Round 2 redirect in progress
Input pass-002 with refreshed commentary and R1 outcomes. Investigate 15 bytes.

### Redirect 002 handoff
Pass-002 still 262145/262160. [R2 evidence](redirect/r2/handoff.md) compares partial donor instructions and altered race entries against narrower generic storage claims. R2-X and R2-R ready for independent review (+8 and +4 proposed, no map edits). R2-T blocked on three ambiguous paired returns. [Ledger](redirect/r2/ledger.txt), [leads](leads.json), [toolkit issues](toolkit-issues.md) NES-01 and NES-02 unchanged.

### Round 3 disassembly in progress
Input pass-002, R2-X and R2-R ready. R2-T remains uncertain. Editorial follow-up for RaceReadCoursePoint tautological target and similar branch names.

## Round 3 · pass-003 · incomplete
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

62726 code, 199431 data including 16 header bytes. 899 Static regions with evidence. Unknown physical bytes in hex
081B6 3C250 3C30A

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
0 | 2417 | 5775 | 8192 | 0
1 | 4200 | 3992 | 8192 | 0
2 | 7541 | 651 | 8192 | 0
3 | 4166 | 4026 | 8192 | 0
4 | 5339 | 2852 | 8191 | 1
5 | 4200 | 3992 | 8192 | 0
6 | 7542 | 650 | 8192 | 0
7 | 5523 | 2669 | 8192 | 0
8 | 5194 | 2998 | 8192 | 0
9 | 1902 | 6290 | 8192 | 0
10 | 2361 | 5831 | 8192 | 0
11 | 2326 | 5866 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 0 | 8192 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 0 | 8192 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 0 | 8192 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 135 | 8057 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 0 | 8192 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 0 | 8192 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 330 | 7862 | 8192 | 0
26 | 595 | 7597 | 8192 | 0
27 | 314 | 7878 | 8192 | 0
28 | 0 | 8192 | 8192 | 0
29 | 0 | 8192 | 8192 | 0
30 | 6434 | 1756 | 8190 | 2
31 | 2207 | 5985 | 8192 | 0

Rounded percentage only. R2-X verified eight clipped donor bytes, R2-R verified four isolated race bytes as Static data. R2-T blocked on independent RTS versus remnants. [Evidence](pass3/handoff.md), [outcomes](leads.json). Reused [analogue scenarios](scenarios.json), zero original execution coverage and no new inputs. [Toolkit issues](toolkit-issues.md) remain two missing features, NES-01 blocks original debugging and NES-02 has an array workaround. map.validate OK, state saved, maps/current.json exported, [verified pass-003](pass-003-verification.json) byte-identical. Commentary and redirect pending.

### Round 3 commentary in progress
Input pass-003, R2-X/R verified, R2-T unresolved. Review affected material and branch naming.

### Round 3 redirect in progress
Input pass-003, R2-T review with verified current commentary. No open commentary backlog.

### Redirect 003 incomplete
Pass-003 and current commentary. [Review](redirect/r3/handoff.md) and [ledger](redirect/r3/ledger.txt) identify 81B6, 3C250 and 3C30A physical hex as the only unknown bytes. 262157/262160 classified. Split vector and stack tests add no distinguishing entry or patch evidence. R2-T blocked, no ready proposals, no new execution or map changes. Coordinator review pending.

### Coordinator rejection review · pass-003
Accepted [R3 review](redirect/r3/handoff.md) after checking the R2 paired-return ledger, R3 stack test and ledger, adjacent assembly, NMI split target and RAM call. The countdown, page setup and drift paths return before the questioned bytes. Direct words in other banks do not establish an entry. The uploaded JSR selects C241. The identified NMI paths dispatch to C0B1 or unwind, and the mapped push checks have limited scope. These checks exclude specific explanations only. The comparable paired exits have branch or dispatch support, unlike these three. Each 60 could independently return without displacing any established instruction, unlike the clipped donor and altered race bytes. Neither a separate return nor residual storage is discriminated. No revised test supported on present evidence. Terminal incomplete classification, no active research blocker or ready lead. Final editorial acceptance underway.

## Terminal handoff · round 3 · pass-003 · classification incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

The rounded value includes 62,726 code and 199,431 data bytes, all Static. The exact complement is $081B6, $3C250 and $3C30A. [R2-T](leads.json) remains unresolved after [rejection review](redirect/r3/handoff.md). No ready leads. This is a terminal incomplete result. Reopen only with a distinguishing contract or new evidence.

[Checkpoint](pass-003-verification.json) and current internal and portable maps verified. Both validators passed, and state, current map, checkpoint map and frozen inputs have matching SHA-256. [Editorial acceptance](../commentary/editorial-audit.md) and [fresh audit](../commentary/audit.json) passed with 902 ranges, 1,680 units and a byte-identical rebuild. [Source](../commentary/source/game.asm) matches the [reading copy](../commentary/reading-after.asm) and verification digest. [Scenarios](scenarios.json) are analogue only. [Toolkit issues](toolkit-issues.md) remain two missing features, NES-01 prevents original emulator startup and NES-02 has the controller-array workaround.

[Archive options](../archive-options.json) checked against the document contract. All 28 Markdown files accounted for, with 12 additional records selected and six duplicate workflow instructions omitted. Title and release evidence in [gameplay](gameplay.md). Scratch 20 MiB, free 22 GiB. No archive execution, cleanup or publication.

## Round 4 · pass-004 · disassembly complete under explicit user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, the restored pass-003 state, export and checkpoint matched the verified SHA-256. Counting each physical byte including the header across all Code, Data and Image regions yielded 262157 single hits, no overlaps and exactly three gaps, below the ten-byte limit. The user explicitly authorized generic Data only for these physical ranges. Each received one map.annotate entry with Manual provenance, confidence 0.0, unknown meaning and no execution view.

Physical half-open range | Decimal offset, length | 8 KiB PRG bank | CPU alias | Region
---|---|---|---|---
[$081B6, $081B7) | 33206, 1 | 4 in PRG window 4–7 | $81A6 | 905
[$3C250, $3C251) | 246352, 1 | 30 in fixed pair 30–31 | $C240 | 906
[$3C30A, $3C30B) | 246538, 1 | 30 in fixed pair 30–31 | $C2FA | 907

The [R2-T](leads.json) structural question remains blocked. As the [prior review](redirect/r3/handoff.md) explains, each $60 follows an existing return in countdown, page setup or drift logic. An independent RTS and residual storage both remain plausible. User authorization settles how to map those bytes without providing structural proof. The 899 unchanged Static regions still account for 262157 evidence-backed bytes. No new execution or reachability claims. [Scenarios](scenarios.json) remain analogue only.

The new internal map covers every byte exactly once with 62726 Code, 158474 Data including the 16-byte header, and 40960 Image bytes. Each physical PRG bank 0 through 31 has 8192 classified and 0 unknown. Bank 4 gained one Manual byte and bank 30 gained two. Header coverage is 16 classified and 0 unknown.

map.validate passed before and after annotation. map.save to analysis/state.json and map.export to maps/current.json match [pass-004](pass-004-verification.json) at SHA-256 3a1c71e041db5f093f09e795b540be68425b1212d66d753f6a531591d62045be. The checkpoint validated and rebuilt byte-identically. Input SHA-256 remains 83f66b806a69c41e341ee4d86d88808d0a22bc35c00fc9e63e291ee31bc50e1a. [Toolkit issues](toolkit-issues.md) unchanged. NES-01 prevents original emulator startup and NES-02 has a controller-array workaround. Free space 22 GiB, scratch 20 MiB before and after. Hand off the three exceptions for commentary review.

[Retained pass record](pass4/handoff.md)

## Round 4 · pass-004 · commentary complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Handoff](../commentary/progress.md) covers 902 ranges and 1,681 units. Three user-authorized Manual Data bytes retain unknown purpose. Preserved [round 3](round-3/commentary/) and matched all 899 static records. Byte-identical verification passed and reading copy refreshed. No new evidence, inputs, toolkit issues or pending source work. Strict audit reserved for coordinator after redirect.

## Round 4 · redirect-004 complete under user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Closure review](redirect/r4/handoff.md) confirmed continuous physical coverage and unchanged Static records. Three Manual Data bytes retain confidence zero. [R2-T](leads.json) remains unresolved as to purpose and code versus data. No new actionable leads. Ready for coordinator audit.

## Terminal handoff · round 4 · pass-004 · complete under user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](pass4/handoff.md) took pass-003 to [pass-004](pass-004-verification.json). The 899 unchanged Static regions cover 262157 bytes, including the 16-byte header. Only [[33206,1],[246352,1],[246538,1]] in decimal physical offset and length received user-authorized Manual Data at confidence zero. Each $60 could be a separate RTS or a remnant. Structural proof for those three remains absent. [R2-T](leads.json) retains that ambiguity after the [prior review](redirect/r3/handoff.md). [Redirect closure](redirect/r4/handoff.md) produced no leads. Commentary and redirect both retained pass-004.

The internal store and portable map passed their validators and match the checkpoint and frozen inputs. [Strict editorial audit](../commentary/audit.json) passed for 902 regions and 1681 units. [Fresh rebuild](../commentary/verification.json) matched the unchanged input byte for byte. The [reading copy](../commentary/reading-after.asm) contains the exact [commented source](../commentary/source/game.asm). No pending review. [Scenarios](scenarios.json) remain analogue only. Two existing [missing features](toolkit-issues.md) concern original mapper startup and controller input. No original execution claim.

[Archive options](../archive-options.json) retain the exception and verified game metadata. Checked all 36 Markdown files against scripts/archive.py, with 17 additional documents selected and nine historical instruction copies omitted. No archive, cleanup or publication. Free space 22 GiB, scratch 20 MiB.

PRG bank | Code | Static data including images | Manual Data | Unknown
---|---:|---:|---:|---:
0 | 2417 | 5775 | 0 | 0
1 | 4200 | 3992 | 0 | 0
2 | 7541 | 651 | 0 | 0
3 | 4166 | 4026 | 0 | 0
4 | 5339 | 2852 | 1 | 0
5 | 4200 | 3992 | 0 | 0
6 | 7542 | 650 | 0 | 0
7 | 5523 | 2669 | 0 | 0
8 | 5194 | 2998 | 0 | 0
9 | 1902 | 6290 | 0 | 0
10 | 2361 | 5831 | 0 | 0
11 | 2326 | 5866 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 0 | 8192 | 0 | 0
14 | 0 | 8192 | 0 | 0
15 | 0 | 8192 | 0 | 0
16 | 0 | 8192 | 0 | 0
17 | 0 | 8192 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 135 | 8057 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 0 | 8192 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 0 | 8192 | 0 | 0
24 | 0 | 8192 | 0 | 0
25 | 330 | 7862 | 0 | 0
26 | 595 | 7597 | 0 | 0
27 | 314 | 7878 | 0 | 0
28 | 0 | 8192 | 0 | 0
29 | 0 | 8192 | 0 | 0
30 | 6434 | 1756 | 2 | 0
31 | 2207 | 5985 | 0 | 0
