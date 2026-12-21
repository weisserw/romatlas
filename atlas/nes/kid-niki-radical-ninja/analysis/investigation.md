# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · disassembly incomplete

ROM classification: 81.18% (212810 / 262160 bytes classified; 49350 bytes unknown).

37825 code and 174985 non-code including 16-byte header. All 1037 regions carry evidence. Editorial review pending. [Exact unknown intervals](p1/unknown.json) are half-open file offsets. PRG counts exclude header.

8 KiB bank | Code | Data | Unknown
---|---:|---:|---:
0|7739|141|312
1|2780|5070|342
2|2010|32|6150
3|2033|3384|2775
4|2021|5708|463
5|66|8126|0
6|1352|5796|1044
7|66|7981|145
8|1511|4804|1877
9|494|7546|152
10|5715|1409|1068
11|494|7546|152
12|1910|4541|1741
13|475|7565|152
14|1858|6006|328
15|66|6860|1266
16|1941|5608|643
17|475|6556|1161
18|2557|1674|3961
19|475|7565|152
20|449|548|7195
21|18|4327|3847
22|909|16|7267
23|339|712|7141
24|0|8192|0
25|18|8174|0
26|0|8192|0
27|18|8174|0
28|0|8192|0
29|18|8172|2
30|0|8192|0
31|18|8160|14

No incoming leads or prior classifications. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. map.validate succeeded, state.json saved and maps/current.json exported. [Map](../maps/pass-001.json) SHA256 1c83190a98a63f7bb4f21dc2742fc29a5cb10d7e4dc338d41ef9aac259c48199. [Source](../generated/pass-001/game.asm) has empty diagnostics. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Replay checklist](scenarios.json), [gameplay](gameplay.md), [opening](p1/intro.json), [natural attack](p1/main.json) and [combined contexts](p1/last.json). Trace detail intentionally dropped at capacity zero, no aggregate drops. 7090 observed code bytes in map, including artificial. Natural menu and R1, assisted R2/3/7/8, bosses and ending confirmed by frames and bank changes. Second session aggregate unique instruction counts progressed 1862, 3620, 3711, 4037, 4448 across short attack/final/endtrace/duel/battle windows. Counts include differing artificial contexts. No claim of continuous execution coverage. One opening timeout, subsequent short windows successful.

Physical pages here mean 16 KiB pairs i mapping to [0,1,2i,2i+1] after MMC1 setup. Reset $FFCE [0,1,30,31] static discover_context budget 100 stopped at mapper write after two candidates. Traced alias [0,1,0,1] at $FFD6 includes distinct page 0 LDY encoding. [CFG](p1/cfg.py) and [classification](p1/data.py) use toolkit opcode lengths, observed entries, fixed jump veneers, repeated stage contracts and bounded branch closure. $BF41 serializes control and PRG via $BF86. $855E consumes marker plus LE destination and restores prior bank via $85AA. $868F pops caller into pointer and dispatches through inline words. Accepted handler groups have coherent branches, shared state and returns, adjacent code or masks constrain table slices. $8714/$8724 LDX absolute overlaps $8715/$8725 LDA #0, both observed, map renders longer path. Pages 2–9 use $C051/$C053 callbacks through $A0AB/$8D33 and screen pointers at $C031. Pages 12–15 use $8B83 directory and $8BA6 expansion. Page 13 $E941 crosses next pointer under simple expansion, so only generic data. [Map construction](p1/build.py) records patterns and boundaries. Scripts document original empty-store run, do not rerun over current state.

Redirect priorities after commentary: recover page 10/11 actor dispatch contracts ($BA07 and $BA19, indexed object states) and page 1 presentation callbacks. Check nested stage handlers and repeated residual structures, including page 7/8 copies of page 6 code before packed tails. Distinguish embedded tables from routines via callback and record boundaries. Additional play should target specific unresolved selectors rather than repeat generic stage visits. Keep static reachability open.

## Redirect R1

[Combined redirect](redirect/r1/handoff.md) on pass-001. [Plan and revisions](redirect/r1/plan.md), [exact ledger](redirect/r1/ledger.json), [starts](redirect/r1/starts.json) and [leads](leads.json). Only proposals, no accepted changes. 49,347 unknown bytes proposed, plus 13 already mapped bytes needing correction. Three isolated bytes held, with alternative tests in handoff. Assisted rounds 4–6 reached.

## Pass 002 · disassembly incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

62831 code and 199326 non-code including the 16-byte header. All 1834 annotations have evidence. 7981 code bytes have Observed provenance including assisted sessions. [Independent checks](p2/check.py) on frozen pass-001, [map construction](p2/build.py), [ledger](redirect/r1/ledger.json), [contracts](redirect/r1/handoff.md). Physical 16 KiB page i maps [0,1,2i,2i+1], fixed page zero leaves upper slots unspecified where independent. All five [leads](leads.json) verified, retry only on conflict.

8 KiB PRG | Code | Data | Unknown
---|---:|---:|---:
0|7883|309|0
1|2780|5412|0
2|3649|4543|0
3|3190|5001|1
4|2021|6171|0
5|66|8126|0
6|2033|6159|0
7|114|8078|0
8|3205|4987|0
9|494|7698|0
10|6287|1905|0
11|494|7698|0
12|2788|5404|0
13|475|7717|0
14|1858|6334|0
15|542|7650|0
16|1987|6205|0
17|951|7241|0
18|3860|4332|0
19|475|7717|0
20|4187|4005|0
21|2667|5524|1
22|5695|2496|1
23|5058|3134|0
24|0|8192|0
25|18|8174|0
26|0|8192|0
27|18|8174|0
28|0|8192|0
29|18|8174|0
30|0|8192|0
31|18|8174|0

R1-actors verified. $BF86 maps 8/9 to 10/11. $BA19 subtracts 39 and $BA07 uses lower kinds directly. Two 39-word dispatches end before separate bodies. Record walk from $C68F and $CA0B gives 112 and 22 terminated lists ending at $C993 and $CB61, maximum kinds 77 and 71. Page 11 $C3FD has eight 40-byte rows ending at selected RTS $C54D. $CC4E matches repeated double-pop exits and $EA12 matches the $EA81 case separator with same tail and next comparison.

R1-scenes verified. Paired indexed loads and indirect jump through $00 at six scene directories. $A7 and $67 state paths, masked subdispatches, $EB74 coordinate boundary and shared exits support extents. $F34D requires Y and $0A/B pointing to a word. Caller open.

R1-stages verified. $0379 slot and $3E phase selectors feed paired reads. Adjacent scans and handlers constrain 5/10 slot and eight phase counts. Page 9 five-byte seeds and repeated banner patterns distinguish data. $C4A6 increments $3B and returns before paired positions, matching sibling phase exits.

R1-tails verified. Pages 14 and 15 yielded exact 3264, 64 and 16 byte expansions ending at $FFCC, $E068 and $FFC4 respectively. Residues match nearby compressed patterns, including shared bank suffix, without assigning ownership.

R1-repair verified. Region 779 retained from 142576 onward. Reclassified [142563,142576) as static code. Page 8 $ECB0..$ECDF matches page 7 $ECA3..$ECD2 exactly. $ECBC branches to $ECD3 and three branches join at $ECD9 before stores and return.

All 92 dispatch slices target instruction boundaries. 90 stacked descriptors skipped, banked calls resolved via selector, direct edges close including the known overlapping $8715/$8725 entries. Reviewed entry contracts and residual data with ledger references, recurring sprite, color, coordinate and parameter groups. Generic Data retains uncertain internal formats. No claim all indices occur. Reused [scenarios](scenarios.json) spanning eight rounds, boss encounters and ending, with [assisted routes](redirect/r1/routes.jsonl) and fetch4/5/6.json confirming 388 new starts (891 bytes) by physical offset and bank context. No new gameplay or edits to RAM. No selector indication for residuals.

Held single bytes at 27679 (1:$EC0F NOP after sound tail), 174871 (10:$EB07 second RTS) and 183950 (11:$CE7E RTS after draw tail). Checked adjacent instructions and sibling JMP/return layouts. Page 11 $E7DB goes straight into sprite data after the same drawing jump. No matching alternate path, distinctive repeated case layout like $EA12, or terminal directory entry. Inert code versus separator remains open. Seek an independent template or indirect entry before retrying. Forcing PC cannot discriminate. Commentary and editorial review pending on new source.

map.validate passed, analysis/state.json and maps/current.json identical. [Checkpoint verification](pass-002-verification.json) byte-identical, [map](../maps/pass-002.json) SHA256 1a5a7795235c083e213623d11d6a10f80233956f0f09436846a2c6aa14da252f. [Assembly](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal review

[Review](redirect/r2/handoff.md) and coordinator decision in [progress](progress.md). Correction to the early/late parity summary in R2, preserved as written for history. Physical 175263 has three rows of eight bytes. For stage indices 0 through 5 the page thresholds are 9,7,6,5,5,6. Below them the six tasks are 0,2,5,6,8,10 and at or above them 1,3,4,7,9,11. Stage index 2 reverses the parity pattern. The two relevant directory words at page 10 $E939 and $E93B both select $EAB7. The correction therefore preserves the rejection of a separate task 5 entry to $EB07. All three offsets remain unknown.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes the user's three manual exceptions. Evidence independently supports 262157 bytes (62831 code including 7981 Observed, 199326 non-code including the header). The other 3 bytes are generic Data with Manual provenance, zero confidence and unknown meaning. The code versus data distinction remains unresolved for those bytes.

Before edits the saved state and current map matched pass-002. The physical complement including the header was exactly [[27679,1],[174871,1],[183950,1]] in decimal offset and length. The user waived structural proof only for those ranges. [R2 review](redirect/r2/handoff.md) still applies.

Physical half-open range | PRG bank | CPU alias | Ambiguity retained
---|---:|---|---
[27679,27680) | 3 | $EC0F | Possible NOP after the sound tail or isolated data. A stacked return predecessor need not be an instruction.
[174871,174872) | 21 | $EB07 | Possible second RTS or isolated data. Both tasks select the same earlier entry.
[183950,183951) | 22 | $CE7E | Possible RTS after the drawing jump or isolated data. The later frame reader gives no backward extent.

All 32 physical 8 KiB banks each have 8192 classified and 0 unknown. Banks 3, 21 and 22 each include one manual byte. The header has 16 classified and 0 unknown. All 1834 prior annotations survived unchanged. Only IDs 1835–1837 were added via map.annotate. No new execution or reachability claims. Five R1 [leads](leads.json) remain verified, none ready.

Validation passed before and after annotation. State, current export and [pass-003 map](../maps/pass-003.json) match SHA256 0916b1d5b520fd6e4057e8db7dfaaeaa9bde52509a0f6ec1a9a20970fdf23f88. [Verification](pass-003-verification.json) confirmed a byte-identical rebuild and unchanged ROM hash. Hand off [pass-003 source](../generated/pass-003/game.asm) for commentary and editorial review. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

### Pass-003 physical coverage

Each row covers one 8 KiB PRG bank, starting after the 16-byte header classified as static Data. Observed bytes are a subset of code. Manual bytes are outside the evidence-backed non-code column.

Bank | Code | Observed | Evidence-backed non-code | Manual Data | Unknown
---:|---:|---:|---:|---:|---:
0 | 7883 | 2825 | 309 | 0 | 0
1 | 2780 | 1186 | 5412 | 0 | 0
2 | 3649 | 857 | 4543 | 0 | 0
3 | 3190 | 244 | 5001 | 1 | 0
4 | 2021 | 377 | 6171 | 0 | 0
5 | 66 | 0 | 8126 | 0 | 0
6 | 2033 | 0 | 6159 | 0 | 0
7 | 114 | 0 | 8078 | 0 | 0
8 | 3205 | 0 | 4987 | 0 | 0
9 | 494 | 0 | 7698 | 0 | 0
10 | 6287 | 0 | 1905 | 0 | 0
11 | 494 | 0 | 7698 | 0 | 0
12 | 2788 | 0 | 5404 | 0 | 0
13 | 475 | 0 | 7717 | 0 | 0
14 | 1858 | 0 | 6334 | 0 | 0
15 | 542 | 0 | 7650 | 0 | 0
16 | 1987 | 805 | 6205 | 0 | 0
17 | 951 | 0 | 7241 | 0 | 0
18 | 3860 | 53 | 4332 | 0 | 0
19 | 475 | 0 | 7717 | 0 | 0
20 | 4187 | 172 | 4005 | 0 | 0
21 | 2667 | 0 | 5524 | 1 | 0
22 | 5695 | 878 | 2496 | 1 | 0
23 | 5058 | 569 | 3134 | 0 | 0
24 | 0 | 0 | 8192 | 0 | 0
25 | 18 | 0 | 8174 | 0 | 0
26 | 0 | 0 | 8192 | 0 | 0
27 | 18 | 0 | 8174 | 0 | 0
28 | 0 | 0 | 8192 | 0 | 0
29 | 18 | 0 | 8174 | 0 | 0
30 | 0 | 0 | 8192 | 0 | 0
31 | 18 | 15 | 8174 | 0 | 0
