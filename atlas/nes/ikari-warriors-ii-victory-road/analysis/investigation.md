# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

ROM classification: 99.99% (262132 / 262160 bytes classified; 28 bytes unknown).

Physical 8 KiB PRG bank | Code | Data | Unknown | Observed code bytes
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 648 | 7542 | 2 | 442
1 | 337 | 7851 | 4 | 0
2 | 0 | 8192 | 0 | 0
3 | 184 | 8008 | 0 | 0
4 | 0 | 8192 | 0 | 0
5 | 184 | 8008 | 0 | 0
6 | 0 | 8192 | 0 | 0
7 | 184 | 8008 | 0 | 0
8 | 0 | 8192 | 0 | 0
9 | 184 | 8008 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 184 | 8008 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 184 | 8008 | 0 | 0
14 | 1011 | 7181 | 0 | 432
15 | 6629 | 1563 | 0 | 970
16 | 0 | 8192 | 0 | 0
17 | 184 | 8008 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 184 | 8008 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 184 | 8008 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 184 | 8008 | 0 | 0
24 | 7846 | 345 | 1 | 881
25 | 7340 | 848 | 4 | 1131
26 | 757 | 7435 | 0 | 503
27 | 205 | 7987 | 0 | 13
28 | 348 | 7844 | 0 | 339
29 | 184 | 8008 | 0 | 0
30 | 7471 | 715 | 6 | 2284
31 | 6495 | 1686 | 11 | 4248
Whole file | 41111 | 221021 | 28 | 11243

Unknown file offsets (hex start + decimal length) 00044+2, 030A9+4, 31F45+1, 32D96+1, 33DBD+3, 3C71B+1, 3CA03+1, 3CF23+3, 3CFF4+1, 3E418+1, 3F02C+10.

926 regions, all with evidence, 52 labels. 5357 accepted ROM instruction starts, 3912 also seen without edits. Context aggregate loss zero on retained trials. Detail intentionally dropped.

No incoming leads. Static evidence and route details in [investigation](investigation.md), [scenarios](scenarios.json) and [gameplay](gameplay.md). ROM-free [current map](../maps/current.json), [verified checkpoint](pass-001-verification.json) and internal [state](state.json) validated. Baseline and pass-001 both byte-identical. Incomplete pending residual role review and full commentary. No claims about unused code. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence and redirect handoff

[d1/build.py](d1/build.py) and [d1/extra.py](d1/extra.py) record annotation construction from an empty map, not resume commands. Load saved state on resume. All CPU addresses below hexadecimal. Page P means physical 16 KiB pair [2P,2P+1] at 8000, [30,31] at C000. Fixed views intentionally omit low pair, actual sample contexts and hits preserved in d1/<route>.json. [Vector discovery](d1/vectors) from FF40 and C000, static budget 2000 returned 171 candidates, no diagnostics. IRQ 51DF unresolved. MMC1 reset and serial register writes at FF40–FFF6 have matched replicas at BF40–BFF6 with local JSR/JMP operands. BFF7 duplicate ID readback, BFF9 RTI independently consistent with adjacent local interrupt vector, no actual interrupt claimed there.

Static traversal supplements accepted opcode roots and explicit dispatch contracts. Fixed C000–C095 and P7 BC00–BCB3 are dense three-byte service jumps to consistent routines. C337 synthesizes coroutine return frames from C43C+even slot plus one for RTS, C41D restores. P12 $801E bounds 118 object selectors, $8027/$802C load the handler for $803A, X iterates slots 2..27. Checked shared tail jumps, indexed slot accesses, branch joins and routine exits. A434 BNE follows nonzero immediate, skips A436–39 referenced by A41C/A425. P13 $8174 masks command to nibble. P0 B000 decimal carry chain and high score comparison, P7 object loaders and P15 free slot scans have coherent independent calling contracts. Static sibling roots listed explicitly in script. Low-window targets from fixed code not inferred from an arbitrary bank. No overlapping accepted starts. References into 9FFF/DFFF are mapper writes, D933,Y starts at Y>=2. D935 pattern classified without claiming full lookup extent.

[d1/check.py](d1/check.py) records gap, reference and boundary checks. Repeated streams and directory words P1–6, nibble masks and six-byte records P7, bitplane blocks P8–10, tile runs P11, period/sequence records P13 and sprite directory + repeated tile/attribute pairs P14. Checked for control conflicts, nearby consumers, instruction density and [long legal runs](d1/scan.py). Repeating values and structured records can decode legally. P0 B000 exceptional score island split out. No precise schema or homogeneous use claimed for mixed blocks. Label StageRecords refers to apparent map-like streams, not a claim of one page per level. Palette and tile lettering interleave in title data.

Residual review for redirect: isolated 60 bytes following terminators or constants lack independent entry evidence, unlike replicated vector-backed RTI. P0 8034–35 may be stride padding in nine-byte wrapper array, B099–9C duplicates score exit then RTS. P12 BDAD and fixed CF13 are short JMPs after divergent exits. Test duplicate tails, alternate dispatch and stack contracts. F01C–25 resembles JSRs into records EDxx/EExx with unmatched final 20, possible stale fragment or data. Investigate alignment against transfer data and adjacent F026 task. No current route fetch or direct call resolves these alternatives. Gameplay permutations unlikely to discriminate them. No lead IDs inherited. Boot/title coverage pagination interrupted after snapshots, counts discarded. Initial 250-frame probe timed out at 20 seconds and was superseded by shorter runs with 120-second bound. No aggregate loss for cited evidence.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

Physical 8 KiB PRG bank | Code | Data | Unknown | Observed code bytes
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 648 | 7544 | 0 | 442
1 | 340 | 7851 | 1 | 0
2 | 0 | 8192 | 0 | 0
3 | 184 | 8008 | 0 | 0
4 | 0 | 8192 | 0 | 0
5 | 184 | 8008 | 0 | 0
6 | 0 | 8192 | 0 | 0
7 | 184 | 8008 | 0 | 0
8 | 0 | 8192 | 0 | 0
9 | 184 | 8008 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 184 | 8008 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 184 | 8008 | 0 | 0
14 | 1011 | 7181 | 0 | 432
15 | 6629 | 1563 | 0 | 970
16 | 0 | 8192 | 0 | 0
17 | 184 | 8008 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 184 | 8008 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 184 | 8008 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 184 | 8008 | 0 | 0
24 | 7846 | 345 | 1 | 881
25 | 7343 | 848 | 1 | 1131
26 | 757 | 7435 | 0 | 503
27 | 205 | 7987 | 0 | 13
28 | 348 | 7844 | 0 | 339
29 | 184 | 8008 | 0 | 0
30 | 7471 | 715 | 6 | 2284
31 | 6495 | 1696 | 1 | 4248
Whole file | 41117 | 221033 | 10 | 11243

Unknown file offsets (hex start + decimal length) 030AC+1, 31F45+1, 32D96+1, 3C71B+1, 3CA03+1, 3CF23+3, 3CFF4+1, 3E418+1.

- R1-screen verified at $00044+2 as Static Data. Eight independently called nine-byte wrappers. Slot five ends at +6 with RTS replacing the normal JMP. Two repeated bytes complete its stride before $8036.
- R1-score verified at $030A9+3 as Static Code. Duplicate of adjacent $B096 score exit targeting $B06E. The score entry saves X,Y in $63,$64 and both comparison paths share this restore and return contract. Entry here unconfirmed.
- R1-shot verified at $33DBD+3 as Static Code. Visibility and cleanup jumps repeated in order at $BC56 and $BE1F with cleanup branches. X still indexes shot flags for $BB93 and impact branch skips to $BDB0. Entry here unconfirmed.
- R1-scroll verified at $3F02C+10 as Static Data. After eighteen upload ends, ten bytes match the $F026 task prefix with all three call targets shifted down $2A0 into transfer metadata. Fourth call truncated at independently seeded task.

[Boundary checks](d2/check.py), [annotation recipe](d2/apply.py), [redirect controls](redirect/r1/results), [leads](leads.json). Only retry if contrary entry or bank evidence appears. P0 [0,1,30,31] for screen and score, P12 [24,25,30,31] for shot, fixed [null,null,30,31] for scroll. Screen upload pointers advance by eight as callers advance by nine. The restore jumps end before $B09C. The middle shot branch at file $33DAE skips cleanup, while $33C0D and $33E16 enter the corresponding cleanup copies. End minus source lengths for scroll are sixteen $240 and two $C0. The $F025 seed resumes at $F026. No build history or runtime entry assumed.

Corrected six StageRecords labels to SampleDirectoryPage1 through 6 and named SampleDirectory at $E2BC. PlaySample drives $4011, selecting low pair [2P,2P+1] from 69 pairs. The initial one-to-one index hypothesis failed. Page one omits indices 1–4, and pages two through five repeat one pair each. All pairs fit. Full pointer arrays, signed lookahead and FF tails checked independently. Preserve this nuance in commentary.

All 930 regions have evidence, 53 labels. Map Observed bytes unchanged. [Retained scenarios](scenarios.json) union 5968 ROM starts including edited states. Earlier 3912 natural starts stand. Reused later combat, encounter, credits and underground opponent selection. Further intermediate stages or purchase variants do not discriminate isolated exits from spacing. No new execution claims.

Incomplete despite rounding. Seven isolated returns and $CF13 remain ambiguous under [local review](redirect/r1/review.md). The duplicate restore does not require an extra return, and the interlude jump lacks the shot pair's repeated control pattern. For redirect compare cross-routine conventions for terminal returns after jumps and data, and independent task transition contracts for $CF13. Next full commentary on [pass-002](../generated/pass-002/game.asm), including r1 shop notes. Internal map validated after load and edits, [export](../maps/current.json) validated and [checkpoint](pass-002-verification.json) byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Physical 8 KiB PRG bank | Code | Data incl. text | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 648 | 7544 | 8192 | 0
1 | 340 | 7851 | 8191 | 1
2 | 0 | 8192 | 8192 | 0
3 | 184 | 8008 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 184 | 8008 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 184 | 8008 | 8192 | 0
8 | 0 | 8192 | 8192 | 0
9 | 184 | 8008 | 8192 | 0
10 | 0 | 8192 | 8192 | 0
11 | 184 | 8008 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 184 | 8008 | 8192 | 0
14 | 1011 | 7181 | 8192 | 0
15 | 6629 | 1563 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 184 | 8008 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 184 | 8008 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 184 | 8008 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 184 | 8008 | 8192 | 0
24 | 7846 | 345 | 8191 | 1
25 | 7343 | 848 | 8191 | 1
26 | 757 | 7435 | 8192 | 0
27 | 205 | 7987 | 8192 | 0
28 | 348 | 7844 | 8192 | 0
29 | 184 | 8008 | 8192 | 0
30 | 7474 | 715 | 8189 | 3
31 | 6495 | 1696 | 8191 | 1
Whole file | 41120 | 221033 | 262153 | 7

Unknown physical offsets, one byte each, $030AC, $31F45, $32D96, $3C71B, $3CA03, $3CFF4, $3E418.

- R2-interlude verified at $3CF23+3 fixed [null,null,30,31] $CF13. Static Code 0.92. $CDC8 BEQ and $CED3 countdown with BNE +11 around the $CEE4 jump converge on $CDE9. The identical jump ends the same task graph immediately before called $CF16, with a parallel duplicated first interlude exit at $CD80/$CDEF. Stop slots 6 through 12 step 2, map scene window, draw message and tail sleep with $C97B preserved. This coherent current target and sibling duplication favor a redundant exit over stale data. $CF10 jumps to $CCEA. No fallthrough or known entry. Only on contrary bank or entry evidence.
- R2-actor rejected at $31F45+1 [24,25,30,31] $9F35. The dispatch frame supports RTS and type $28 starts at $9F36, but the six comparison tails all test carry from JSR and skip release by +3. Here CMP #$10 feeds BCS +0 into release on both paths. Type $27 returns for low phase via BCC backwards, opposite the BCS condition. The paired logic supports the existing hit handler through JMP, without distinguishing a vestigial return from a spare byte. Reopen with an independent terminal convention for phase tests or new entry evidence.

[Checks and annotation](d3/apply.py), [lead history](leads.json), [remaining six decisions](redirect/r2/review.md), [controls](redirect/r2/results). Reused [scenarios](scenarios.json) covering natural play and edited later combat, boss, credits and shop. No new runtime claims. Additional play or forced returns would not distinguish these isolated bytes. All connected task and actor paths are mapped.

Incomplete. Next review [pass-003 source](../generated/pass-003/game.asm) for commentary, then consider whether a shared convention predicts isolated $60 bytes at both code and data boundaries. Validated internal map and export, all 930 earlier regions preserved. [Checkpoint](pass-003-verification.json) byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Pass-004 · User-authorized closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before mutation the unique physical complement of pass-003 matched the authorized decimal offset and length pairs exactly, including the 16-byte header in addressing.

`[[12460,1],[204613,1],[208278,1],[247579,1],[248323,1],[249844,1],[255000,1]]`

The [prior review](redirect/r3/review.md) left each $60 ambiguous between RTS and spare storage. Under the user's explicit exception, [map.annotate](d4/apply.py) assigned only these bytes unlabeled generic Data with Manual provenance and zero confidence in the structural interpretation. Meaning remains unknown. $B09C uses [0,1,30,31], $9F35 and $AD86 use [24,25,30,31], and $C70B, $C9F3, $CFE4 and $E408 use fixed [null,null,30,31]. The [lead decisions](leads.json) stand, including rejection of R2-actor as inferred code. No new research, play or execution claims. The [scenarios](scenarios.json) still cover 5,968 ROM instruction starts including 3,912 natural starts.

All 32 physical 8 KiB PRG banks (0 through 31) individually have 8,192 classified bytes and zero unknown. The header has 16 classified and zero unknown. All 931 earlier regions survived unchanged. Internal validation, save, export, portable validation and recount passed. The [pass-004 rebuild](pass-004-verification.json) matched input/game.nes byte for byte in toolkit verification and cmp. [No toolkit issues found](toolkit-issues.md).

Handoff for commentary and audit of [pass-004 source](../generated/pass-004/game.asm) and [map](../maps/pass-004.json). Classification is complete under the authorized exception. Preserve the uncertainty of the seven manual assignments.
