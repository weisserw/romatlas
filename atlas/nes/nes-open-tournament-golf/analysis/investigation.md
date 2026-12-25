# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Evidence and limits

[Map construction](map1.py) and [inspection helper](check1.py) record physical offsets with header, static worklist and exact contracts. Helper uses opcode names and modes from configured toolkit checkout. Map script is historical, only for empty state. Cold vectors NMI D2BF, reset FFF3 and IRQ CD73 in last page. analysis.discover_context static budget 4000 with initial slots 0,1,30,31 returned 28 candidates and 12 references, no diagnostics. Mapper reset write at FFF4 limits propagation. Alternate upper pages have repeated SEI, INC FFF4, JMP FFF3 and vectors. Reset causes fixed page to take over before JMP, so duplicated JMP is structural only. Observed fixed execution uses a representative compatible lower pair per region. Full contextual variants preserved in local roots. Static null lower slots explicitly leave mapping open.

RPC trace summaries and roots in boot1, play1, later1, patch1 and award1 JSON. No aggregate drops. Capacity zero intentionally discards detail. Boot trace timed out, retained actual bounded prefix. Resets between branches by snapshot and trace.clear. Independent cold session for menu. No RAM opcode promoted. Added 1853 ROM opcode starts boot then 1851 more across Stroke and 75 more across Training including patch, then 747 more via artificial tournament end. See scenarios for frame budgets, exact edits and observations. At tee, SP F8 with returns 88EF,87F7,82B3 in stack and saved temp. Discarding swing subcalls restores top-level SP FF. Bank pair 26/27, 84B7 increments 94/95, wraps hole at 18 and compares 95 with 85D2 indexed by 0100 (mode 1 threshold 18), then branches to 84F9. This tests the transition only. No scores synthesized.

Ordinary direct calls, jumps and branches from validated entries plus matching fetches. No propagation past ordinary JSR except separate roots, or unresolved mapper writes. Suppressed impossible fallthrough from LDA #03 BNE at file 35E26 into offset arrays. No conflicting instruction boundaries or unofficial paths. Recurrent JSR structures separately checked for stacked argument decoding, operand domain and valid connected handler paths. D372 takes bank and entry, D352/D35A serializes bank, D3BE jumps via 4E, D372 restores caller bank. CE84 adjusts return by two, D41A via D436 by six, D45F by three. D494 reads destination, count and stream list. D4C3 through D595 consumes commands until FF, short low five bits plus one or extended ten-bit count plus one. Literal length, one-byte repeat or increment, two-byte pair or back-reference. 105 distinct headers and 86999 bytes including inline fields across all four contracts. No PPU image boundary claim. Other data via repeated tile, coordinate and pointer patterns, neighboring anchored code or stream edges, uniform tails and control-flow conflict checks. Excluded decimal page 10 handler cluster near 9B57 from data. Revisit if contrary code arises.

### Open questions for redirect

P1-A. Recover variable inline dispatch via D227 and D267, including sentinel, pointer destinations, return behavior. Follow callers through page 13 mode loop and page 5 drawing functions. D372 argument decoding and four inline formats already covered. Investigate ordinary call return safety and branches around adjacent arrays before broadening paths.
P1-B. Investigate page 11 (16 KiB decimal) text bytecode interleaved with handlers. A072 rank pointers, A078 AMATEUR text, dialogue around 9B00 and B000. Separate command payloads from CPU routines. Page 10 9B57 appears to save fields to 06D8 onward then indirect dispatch. Determine table extents and callers.
P1-C. Match concession via Select distinct from Tournament. Use targeted enabled trace windows if mode dispatch cannot be resolved statically. Other training repetitions have diminishing yield, actual unpatched full round, putting and alternate endings unresolved. No incoming leads rejected or blocked.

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

### Pass 002 review details

See [contracts](redirect/r1/report.md) for page notation, root inventory, method and static limitations. [audit2.py](audit2.py) operates only on the pass 001 inputs including maps/current.json at that revision. The frozen redirect ledger matched its reconstructed rows. No conflicting prior code, data or alternate boundaries. [results2.py](results2.py) checked unique coverage from the saved internal records.

* R1-code verified. Two ledger cuts at 9:A000 and 11:A000 split STA zp at 9FFF, so the annotations cover each instruction through its operand in the next 8 KiB slot. Checked every resolved JMP and JSR into ROM against starts. Fixed CD70, D2F7 and E4F5 follow explicit page 13,14,13 loads. D986 loads 09 before D352 and D98D dispatch, independently connecting 9:B057/B05D/B068/ACCB. CFF5 rebuilds the return past a word and indexes pairs via 00. D01F reads the second byte and D025 tests it, skips to RTS or advances index and loops after CE84. Separate starts conditioned on fixed page availability after stores at D01C and D022. No evidence ROM operands really change. 11:80C7 transfers to the precise 80AE loop exit, repeated in a parallel 80F8 loop, between a back jump and next setup. 14:8A44 transfers to 8AD1, the same continuation selected from 8A6A and 8A74, fitting exactly between another jump and the 8A3F branch target. Both fit local control and lack a competing table pattern. Symmetric ten-LSR runs at 14:80D7/EF lead to complementary min-one subtraction/addition. Actual entry into these sequences remains open.
* R1-inline verified. Checked D227 and D267 scan stride and stacked sentinel resume, each handler start including page 9 dispatch, 9490 and 8A56 inclusive range triples and 8A14 pair stride. D8A2 adds two at stack offsets 3/4, CE88 pulls its own caller return. 9:9E1F runs four increment-or-skip shifts for 16 words. 10:9B75 nonzero selectors doubled against 9BA2/3 for three words before 9BAA, corroborated by initializer, trampoline and field restore.
* R1-assets verified. 12:94A8/94BB and A8EB load words and set 27 to page 8, D684 switches, D693 hands off to D494. Rechecked stream commands through FF and list counts with pack.py. Repeated B035 supports the last word as data without a seventh selector claim. D80A and F881 consume 32 and five bytes, split adjacent palettes. 11:95E7 indexes 962E followed by the four-byte loads from 9648 for F9. 12:86D4 calls through 899F, contiguous callback words end before null at 8B33.
* R1-data verified. Reviewed references and small fragments after code, including 14:841C countdown 5..1 from base 841B, 9:9FFB immediate address pair, 13:A16B immediate pointer and 10:9B50 packed tail. 9:B38B and 13:AC85 small repeated constants between paths, 13:B3A0 descending levels after JMP with no plausible continuing code. Broader recurring patterns and exclusions detailed in redirect report. CE75/7E/84 records split using mode, dimension flags, pointer or payload length. ACF4 copies ten name bytes, AD11 strips high terminator bits across 36 names ending exactly before AE23. Separated these and rank, country and hole count strings as Text. Mixed F8 and script commands retained as Data. Exact formats of other packed tables and natural use of isolated code remain open. No reason to retry these structural leads absent contradictory evidence.
