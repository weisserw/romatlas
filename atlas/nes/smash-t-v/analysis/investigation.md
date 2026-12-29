# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

No incoming leads. The original baseline report confirms byte identity. The first interrupted gameplay run left useful snapshots but incomplete play and boss logs. [Scenarios](scenarios.json) distinguishes durable replay roots, sampled ordinary gameplay, boss shortcuts and artificial ending. The $F1FD test for negative room returns through $F205. At f1350 the top return addresses in finish0.ram are ECE6 and E0C4, matching JSRs $ECE4 and $E0C2. F205 keeps SP FB while direct ending $E0E3 discards those two return words. Both routes tested with buttons reissued. The scroll-only FF shortcut stalls because this route misses the completion check. No further ordinary repetition warranted after shared actor and terminal paths.

[Batch record](d1/batch.log) shows incremental fetched instruction starts in filename order and 3070 unique starts. Capacity zero intentionally drops individual events. Completed new logs show zero aggregate drops. Preserved boot/starts lack original trace configuration or exact pre-snapshot timing. Use the positive contextual fetches only. No claim of absence or complete coverage. Full effective contexts remain in d1/*.contexts. Region views include up to 16 representatives for fixed code with many slot combinations after the API rejected a longer list. No CPU alias discarded. This documented-in-log limit did not block work.

[Classifier](d1/classify.py) and [region builder](d1/mapround.py) give exact offsets and bank arithmetic. Discovery over reset and interrupt words produced 31 matching candidates without budget stop or diagnostics. Boot starts [0,1,14,15]. MMC3 $E037 sets inverted PRG layout with banks 14 and 15 fixed at $8000 and $E000. $E4D8/$E4EB load slots A/C with R7/R6. Reachability beyond fetches is unresolved. For static flow use only same-window and fixed edges, direct branch and ordinary call continuation, stopping at indirect jumps, returns and unconditional transfers. Additional immediate contracts include bank 3 C000/C0BA from E09A/E0B4, C178/C256/CD6E from F7F1/F1E6/EE27, bank 1 C000/DE74 from E0D3/ED68, bank 9 BC54 from ED2A and bank 13 B6D3/A054 from F1B5/FEAC. Inspection found no overlapping paths or unofficial opcodes. Independently bounded routines include E343 PPU address/transfer, E432/E43B complementary control-bit setters, E6F1/E73D/E748 mapper interrupt paths ending at matching interrupt continuations, EE53 scroll and room setup, FE6F slot creation, 9441 nibble conversion, 9AA4 frame and display sequencing and 9B6A RAM clear loop. No caller claims inferred from these contracts.

Bank 5 A000 installs bank 4 and indexes 48 slots via $0546/$0576. A117/A18F each span 120 bytes. Paired addresses yield A327 onward in bank 5 then C56D onward in bank 4 with common A01F loop exit, RAM slot accesses and tail jumps. Bank 11 A4C4/A4D4 independently use the same selector and four adjoining 120-byte columns ending at A6C4. Pairs produce coherent aligned handlers including repeated one-byte returns and shared tails. Other split dispatch sites C2C2 bank 3, B29F bank 5, B8D0/B8DE/BBCF bank 13 use adjacent columns, matching entries and consistent register/return contracts. See tables in classifier. Table ranges rely on column spacing, adjacent structures and complete target graph consistency. No natural use asserted for every index.

Data inspection included same-window operand references, [gap checks](d1/gaps.py), [short ranges](d1/small.py) and [alternative decoding scan](d1/audit.py). Long apparent decodes in repeated 01, A4/A5, 0A, 88, B9 or 8C runs and packed rising/falling nibbles do not exhibit routine structure. Banks 0/10/12 share closely patterned streams, 2/6/9 include palette rows and repeated tile grids, 7/8 show address columns and recurring tagged records alongside packed streams. Mixed banks contain parallel constant arrays, signed movement sequences and repeated fields between bounded routines. Generic regions describe non-code only. See map evidence for physical extents and selected operand bases. Copyright tails and space-padded titles use Text. CHR uses the iNES PPU partition. No assertion about original linker layout or exact compression.

Redirect should compare bank 4 A01F tail jumps to neighboring exits and repeated actor templates, bank 11 A617 byte pairs to X restoration and skipped decrement paths, A020 to E43B display state, AC50 to adjacent handler stubs, and 1C E4 pairs to indexed accesses across both handlers. Check $EA05–08 for embedded pointer or register setup. These very short islands lack clear ordinary inbound paths and need independent register or data contracts. Neither valid decoding nor absent execution suffices. Also review broad generic spans for contradictory embedded code. No rejected prior leads.
ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

Code 36677, including 6879 fetched bytes. Data 225457. All 727 regions carry evidence, 51 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1395 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 409 |
| 4 | 6500 | 1686 | 8186 | 6 | 0 |
| 5 | 6563 | 1629 | 8192 | 0 | 124 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4760 | 3416 | 8176 | 16 | 140 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 301 |
| 14 | 3215 | 4977 | 8192 | 0 | 1549 |
| 15 | 7201 | 987 | 8188 | 4 | 2961 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.

Unknown physical start + decimal length (hex starts)

- $08994 + 3
- $098B8 + 3
- $16030 + 3
- $1622F + 2
- $162B0 + 2
- $16334 + 2
- $163C2 + 2
- $16C60 + 1
- $16CD3 + 2
- $16D67 + 2
- $1EA15 + 4

## Round 1 continuation from pass-001

The controller warp hypothesis was verified from m0 without edits. [Picker](d1/picker.py) was interrupted after pick6. Only use its first five blocks through pick4 for the final route, then [extension](d1/extend.py). Initial longer [combat trial](d1/combat.py) reached a still-running introduction after 432 frames, before interruption. No aggregate from that attempt. Resuming the longer route required fresh intermediate snapshots because pass-001 saved boss frames and RAM only. The extension saves intro, mid and fight snapshots. Its test order is Circuit 1, Circuit 3 then Circuit 2. Final combat captures and accepted instruction coverage are distinct from the earlier title screens. Neither forced victory nor natural arrival is inferred.

[Sample boundaries](d1/samples.py) follow the PCM playback loop, found while inspecting $CDE8/$CDC0 during the voiced banner. $6E0D–$6E30 is four 9-byte columns ending exactly at ASCII fill, read by bank 3 $CD6E–81. Delay is followed by low address, high address and physical bank passed to $E4D8. Each pointed record starts with little-endian output count N, $10, and sixteen 7-bit levels copied to zero page. $CDA8–FC uses high then low nibbles to index the levels written to $4011, decrementing count per level. File end exclusive is start + 19 + ceil(N/2). All nine records fit one mapped slot each and end at an independent adjacent record, palette, code or copyright. This refines generic data and does not claim every sound played. [Upgrade](d1/upgrade.py) checks every new fetched address against its exact instruction boundary, alias and physical slot in pass-001. New fetched runs are split from Static and inserted by map.annotate. Context sets for previously Observed boundaries remain available separately in the route evidence.

Final [pass-001b](pass-001b-verification.json) preserved the 26 unknown bytes and verified the exact image. [Extension logs](d1/extend.log) have zero aggregate drops for all four routes. [Incremental starts/bytes](d1/upgrade.log) in order were 44/100 for the picker, 186/446 for Mutoid Man, 135/302 for the Circuit 3 fight and 162/367 for Scarface. Compare d1/fight{0,1,2}.png to corresponding battle{0,1,2}_2.png and _3.png. Each shows movement of both player and boss. Scarface score rises from 0 to 100. [Live ID checks](d1/report.py) intersect $0546 active slots and $0576 IDs with A117/A18F and actual mapped fetches. See [scenarios](scenarios.json) for addresses. No new unknown execution or conflicts. Remaining tests in pass-001 handoff unchanged. Representative boss combat supersedes the earlier deferral. Further bonus or encounter permutations have low expected return for these small isolated residuals.
ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

Code 36677, including 8094 fetched bytes. Data 225457. All 843 regions carry evidence, 61 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1415 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 509 |
| 4 | 6500 | 1686 | 8186 | 6 | 406 |
| 5 | 6563 | 1629 | 8192 | 0 | 451 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4760 | 3416 | 8176 | 16 | 334 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 365 |
| 14 | 3215 | 4977 | 8192 | 0 | 1638 |
| 15 | 7201 | 987 | 8188 | 4 | 2976 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.

Unknown physical start + decimal length (hex starts)

- $08994 + 3
- $098B8 + 3
- $16030 + 3
- $1622F + 2
- $162B0 + 2
- $16334 + 2
- $163C2 + 2
- $16C60 + 1
- $16CD3 + 2
- $16D67 + 2
- $1EA15 + 4

## Round 1 redirect from pass-001b

[Review](redirect/r1-slots/review.md) and [exact gap ledger](redirect/r1-slots/check.log) replace missing-entry screening with consumer bounds and independent stack and register checks. Seven proposals in [leads](leads.json) for all 11 intervals. The single skipped return and shot reloads have separate caveats. Nothing accepted here. No new gameplay, state or map change.

## Round 2 disassembly, pass-002

All seven leads verified as Static. [Independent checks](d2/check.py), [results](d2/check.log), [prior source review](redirect/r1-slots/review.md) and [annotations](d2/accept.py) document the exact boundaries. [Validation](d2/accept.log) succeeded. All previous regions preserved. No retry warranted absent conflicting use or evidence of an entry. File offsets below include header and are inclusive hex.

- R1-results $1EA15–18. Player counts 1 and 2 read split columns from biased bases in fixed bank 15. R7 selects bank 9. Each stream independently expands to 960 tiles plus 64 attribute bytes, contiguous from $A821 to $ACE2 exclusive.
- R1-awards $16CD3–D4 and $16D67–68. Bank 11 uses $16 as collector 0/1, saves ActorParam and aims at each indexed X and Y=$17. Bank 5 kind 23 tests both X endpoints by that parameter. The following wrapper and category bytes exclude longer lists.
- R1-exits $08994–96 and $098B8–BA. In [14,5,4,15] these JMPs match 178 mapped exits and end at indexed behaviors 80 and 109. The final shard word and called corner initializer RTS independently bound the starts. $A01F restores $1E and retains the outer return. Correct the second old source note about a preceding table.
- R1-player $1622F–30 and $162B0–B1. Bank 11 STX $17 at $A1DA/$A25B matches LDX before DEX/BPL to $A1BF/$A240. Hit exits and miss branches skip both reloads.
- R1-shot $16334–35 and $163C2–C3. The same reloads between dispatch exits and DEX/BPL to $A2D3/$A361 repeat the player sequence in both shot loops. All four back edges land on the same slot flag test after LDX #$1F. This supports copied instructions even though neither shot loop saves target $17. Outer source X uses $16.
- R1-gray $16030–32. JSR from bank 11 to fixed $E43B clears grayscale and balances the stack before $A023 initializes scan state. Caller return retained. Bank 5 branch alias excluded. A data interpretation lacks a consumer and would leave a precise helper call at the scan boundary unexplained.
- R1-return $16C60. Bank 11 $AC50 is the only second RTS without dispatch selection among 123 adjacent pairs checked in $A6C5–B4FF. That exception limits any selection claim. Four distinct selected peers place a bare return immediately before the identical HitPlayer wrapper. The indirect dispatch inherits a JSR return word. The preceding attack already ends at $AC4F. A pad would align nothing at $AC51 and lacks parallels among the other pairs. Accept as lower confidence standalone RTS. Both kinds 26/27 bypass it.

No natural use inferred for these sites. Reused [scenarios](scenarios.json) covering mode selection, arena, Circuit Warp, artificial combat across all three circuits and artificial terminal screens after the stalled corridor. No new execution. Forcing entry would not distinguish code from data. [Map](../maps/pass-002.json) matches state and current export. [Rebuild](pass-002-verification.json) is byte identical. Structural classification complete. Current-source commentary and final editorial verification still pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 36695, including 8094 fetched bytes. Data 225465. All 854 regions carry evidence, 72 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1415 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 509 |
| 4 | 6506 | 1686 | 8192 | 0 | 406 |
| 5 | 6563 | 1629 | 8192 | 0 | 451 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4772 | 3420 | 8192 | 0 | 334 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 365 |
| 14 | 3215 | 4977 | 8192 | 0 | 1638 |
| 15 | 7201 | 991 | 8192 | 0 | 2976 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.
