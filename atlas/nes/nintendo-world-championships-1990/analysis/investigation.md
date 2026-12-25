# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### P1 method and next tests
Historical builder p1.py expects initial empty state and diagnostic copy. Do not run against current map. Baseline inspect and SHA verified, cmp showed only byte 6 changed (battery cleared) for configured release emulator in separate process. All diagnostic roots were checked against original PRG identity, CPU and physical bank translation. Frame aggregates in roots*.json only for sampled windows. See scenarios.json for input correction and evidence. Scratch usage before pass 0, at verification 18 MiB with 22 GiB free.

Reset $FF00 [0,1,2,3] initializes PPU, serial routines $F1A9/$F1E5/$F1BD shift five bits, $A000 serial 0/16 unlock then 0 returns to menu page. NMI $8005. $86DC copies $F000..F1FF into $6000 RAM. $6020 blanks, uploads 32 pages from [12..15] via $6164 to PPU, reads $8518/1C/14 arrays to select event through RAM then JMP ($FFFC). Event NMI/reset vectors, copied IRQ and equivalent diagnostic frames constrain active contexts. $8514 values 2,8,4 for games. Race control 2 with PRG 15 maps [28..31], fixed high pair after initialization. Additional banked entries use explicit contracts, e.g. $FF00 serial PRG 1 then JSR $B800 (RTS), PRG 4 then JSR $A800 title. $8000/$A000 in [26,27,30,31] have JMP stubs into coherent PPU, sound and pad loops using fixed routines, no live selection claim.

discover_context yielded 69 candidates, no diagnostics. Extended separately by bounded official direct CFG in p1.py, calls need RTS path for continuation, mapper stores terminate except reviewed serial bodies. $8975 reads inline address via $89FE and advances caller return by two. $8B45 stack-pop script jump uses eight handler addresses. Rejected impossible fallthrough into $C208 after complementary branches. BIT tricks at physical 8213/E3FB include immediate loads starting one byte later, mapped longer encoding. Identical long Mario instruction groups in lower chip retained by exact whole-group equality with same CPU layout. Inspect additional duplicates before extending. Tile decode pass1/tiles.py, indexed references, PPU write signature and repetition inspection distinguished data banks from embedded code at physical 27810, 32810, 34010, 36010. No detailed race stream format claim.

Post-checkpoint lead for redirect: physical B6B..FCC, FCC..142D and 142D..1FB4. Check PPU consumers $8975 and $82D7 separately. Little-endian words from physical 602..618 resolve to eleven message starts in menu, stepping 3+length until FF reached consecutive endpoints through 1FB4. Also review $8975 inline words and SMB $8D3F stack dispatcher. Resolve post-switch slots and call return continuations in racing. RAM uploads require source/destination correspondence, not ROM execution views. No edits beyond checkpoint.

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
