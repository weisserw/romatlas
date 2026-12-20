# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 1 — IronSword, incomplete
No incoming leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) document hypotheses, inputs, outcomes and artificial boundary. Cumulative unique sample gains fall to zero on alternate $3B passwords. Position-triggered encounter, victory, thanks and credits then independently confirmed. No reason to repeat these routes unchanged. Other shops, deaths, side paths and natural ending untested. All snapshots session-local.

[flow1.py](flow1.py), [tables1.py](tables1.py), [inspect1.py](inspect1.py), [check1.py](check1.py), [map1.py](map1.py) record the pass methods, not resume scripts. Map construction assumed empty state. Physical offset = 16 + 32768*b + PC - $8000, four 8K slots 4b through 4b+3. Vector discovery (56 candidates, no diagnostics or disagreement) and toolkit opcode lengths supplemented by local branch/call walk from vectors, NMI callbacks installed through $8C66, dispatch roots and trace aggregates. No invalid decodes after barriers. Do not follow BMI at 0:$8047 into signature or BNE at 6:$CD98 into image on impossible fallthrough. Bank 0 $80A9 sets $C2=$80. Replicated $FFC0 saves bank, combines A with mirror bits, calls ($C1) via $FFDA using Y as offset, restores bank and returns. Contiguous JMP vectors at each bank base fit that ABI and converge on coherent handlers. All direct mapper stores outside tail were checked for retaining PRG bits (mirror toggles in banks 0/1). Tail follows bank changes separately. Reset selects bank 0, NMI forces 0 for ($0452), default $FF9A switches to 7 for audio then restores $C5. Identical trampoline sections including post-store continuations classified structurally as replicated code independent of reachability. IRQ words resolve to RTI bytes flanked by table/padding/code.

Indirect handlers via split low/high bases at 0:$906E/$90AF, $9957/$99CD, $A10B/$A14A, $CA67/$CA77, $F6A1/$F6AB, $B788/$B78E, 1:$8D6C/$8D70, 7:$A8AD/$A92B and interleaved 7:$83CF. Consumer load pairs feed indirect JMPs. Base separations and following routines constrain candidate extents. Nonzero targets yield aligned, connected logic with shared state (object arrays $02BE/$030A, area $42, APU registers for audio), returns or shared tails. Zero slots skipped. No all-selector reachability claim. 34 alternate +1 entries consist of BIT swallowing two bytes or LDA #$C8 swallowing INY, with paths merging immediately. Primary longer encoding retained, note both in commentary.

Disconnected slices in tables1.py last list use state and endpoint contracts. Examples include parallel $B515/$B52C/$B543 bank service choices with common join, $C882 four bit tests and PPU tile strips, $D2B4 two signed coordinate checks returning boolean, $D31E and 7:$CE35 matching velocity additions, $E13E/$E18C/$E411 masking render bits before common transitions, $E4A8 player and object initialization, 1:$8F07 bounded add, 2:$947D/$9583 prefixes feeding neighboring tile probes, 7:$A9FF paired image slots then sound tail. Static certainty lower than observed, no known caller required. RAM $039B is synthesized by $C6B2. $03FC source contract recorded in [NES-1](toolkit-issues.md) and annotated after first checkpoint.

Data review included all gaps, references, legal streaks with repeated common opcode hits and boundary bytes. Large bank 1 split offsets and tile fields, bank 2 five-byte position-like tuples, pointer runs and dense repeated low fields, banks 3/4/6 bitplane-like bands, bank 5 repeated stepped words and map-like fields, bank 7 audio parameter pairs and graphics patterns. Apparent control runs such as 1:$A835 repeated spaces, 2:$A87B stepped words, 5:$901A regular pointers and 7:$A19B alternating $04 tokens are inconsistent with surrounding code and fit recurring data. Generic Data avoids claims about internal formats. Small gaps frequently have parallel indexed consumers or palette-like triples and repeating steps. Padding tails verified uniform. Future reviewers should audit embedded islands and secondary entries if new references appear.

Open questions for redirect: in banks 1–7 $FFE3 = 4C FF FF directly after mapper store. Distinguish replicated jump placeholder from fill boundary. Bank 0 $B145 ends palette-like triples with $60. $BD03, $D2B3, $D83E and 7:$B676 are isolated RTS candidates. 0:$CF7D is JMP $CFD3, 2:$8FC3 CLC RTS. Need independent return/flag, table or template context beyond short valid decodes. No speculative continuation through them. No further large easy batch.

### Pass 1 measurements — incomplete
Static structural analysis plus bounded gameplay samples in [scenarios.json](scenarios.json), no incoming leads. See [investigation](investigation.md) for dispatch evidence, bank handling, residuals and limits. All classified regions have evidence. 4364 distinct sampled ROM instruction starts including artificial state, separate from classification. Observed region count in bytes excludes some alternate entries. Code 54742, data including header and padding 207387. Editorial review pending.
 
Bank, code, data, classified, unknown, unknown physical file offsets in hex
1211 regions, 9159 Observed bytes
header 0 16 16 0 
0 27247 5514 32761 7 03155 03D13 04F8D 04F8E 04F8F 052C3 0584E
1 4335 28430 32765 3 0FFF3 0FFF4 0FFF5
2 4091 28672 32763 5 10FD3 10FD4 17FF3 17FF4 17FF5
3 1561 31204 32765 3 1FFF3 1FFF4 1FFF5
4 2757 30008 32765 3 27FF3 27FF4 27FF5
5 893 31872 32765 3 2FFF3 2FFF4 2FFF5
6 496 32269 32765 3 37FF3 37FF4 37FF5
7 13362 19402 32764 4 3B686 3FFF3 3FFF4 3FFF5
ROM classification: 99.99% (262129 / 262160 bytes classified; 31 bytes unknown).

[Baseline](baseline-verification.json), [first map](pass-001-verification.json) at 262110 classified and [current verified checkpoint](pass-001b-verification.json) after RAM template annotation all rebuilt byte-identically to ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. map.validate, save, export succeeded. [Toolkit](toolkit-issues.md) one documented missing feature NES-1, no bugs or blocker. Disk 23 GiB free, scratch about 200 KiB.

### Round 2 — disassembly handoff, incomplete

[Pass 2 evidence and remaining questions](disassembly-2.md). Verified R1-NMI, R1-PLAYER, R1-PROBE and R1-HUD, adding 27 Static code bytes. R1-COLOR, R1-DOUBLE and R1-WAIT remain blocked. Reused prior scenarios. Commentary next.
[Checkpoint](pass-002-verification.json) validated, saved and exported. Byte-identical rebuild ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 8e9966cd91f4a8dd757a19358372d143586aa6437458cc1954bf35ca9c19a68c. [NES-1](toolkit-issues.md) one existing missing feature, no bugs or blockers. Disk 23 GiB free, scratch 4.8 MiB before and after.

54,769 code and 207,387 data including header and padding. All regions have evidence, unique byte union checked. Execution unchanged at 4364 sampled ROM starts including artificial routes. Bank, code, data, classified, unknown and remaining physical offsets follow.

```
1221 regions, 9159 Observed bytes
header 0 16 16 0 
0 27251 5514 32765 3 03155 052C3 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13365 19402 32767 1 3B686
ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
```

### Pass 003 measurements — incomplete

[Evidence and decisions](disassembly-3.md). R1-DOUBLE verified both Static returns, R1-WAIT blocked after correcting the caller attribution, R1-COLOR unchanged. Reused progression. 54,771 code and 207,387 data including header and padding. Every region has evidence and unique physical coverage checked. No new execution, 4364 sampled ROM instruction starts including artificial cases. [Checkpoint](pass-003-verification.json) validated, saved, exported and rebuilt byte-identically to ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 3458880a7e008968dcdfa545fb327ecb51881ac79a093688ff8001402dd94456. [Toolkit](toolkit-issues.md) one existing missing feature NES-1, no bugs or blockers. Disk 24 GiB free and scratch 4.8 MiB before and after. Commentary next.

Bank, code, data, classified, unknown, remaining physical offsets in hex

```
1223 regions, 9159 Observed bytes
header 0 16 16 0 
0 27252 5514 32766 2 03155 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13366 19402 32768 0 
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
```

## Round 4 — pass-004 complete under the user’s two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data for this batch only. Independent evidence still supports 262,158 bytes. The two additional bytes have Manual provenance, confidence zero and unknown meaning. Neither classification establishes execution or rules out code.

[Preflight and edit](pass4.py) matched state and current map to [pass-003](../maps/pass-003.json), verified input identity and found exactly [[12629,1],[22606,1]] uncovered, below the ten-byte limit. Both are $60 in AxROM bank 0 with effective slots [0,1,2,3]. The [terminal review](redirect-3.md) still applies.

- File $03155 (12629), CPU $B145, R1-COLOR. The stepped pairs end at $B144. A separate field or RTS could precede the selectors at $B146.
- File $0584E (22606), CPU $D83E, R1-WAIT. The self-loop has no fallthrough or established bypass preserving a caller frame. A spare RTS or scalar could precede the independent entry at $D83F.

Both [lead hypotheses](leads.json) remain blocked pending new evidence. No ready leads, new research or gameplay. Execution totals remain 4,364 sampled starts and 9,159 Observed bytes. All prior regions preserved. Internal validation and export passed, [pass-004 rebuild](pass-004-verification.json) byte-identical. Map SHA256 1cf2584dd065da4a933f219a0a61b6dba76ae2e1affe010dc1b585a0ff8e38d6. [NES-1](toolkit-issues.md) remains nonblocking. Ready for commentary.

Physical bank counts include both Manual bytes in bank 0. Total 54,771 code and 207,389 data including header and padding.

```
Bank     Code   Data   Classified Unknown
header      0     16      16       0
0       27252   5516   32768       0
1        4338  28430   32768       0
2        4096  28672   32768       0
3        1564  31204   32768       0
4        2760  30008   32768       0
5         896  31872   32768       0
6         499  32269   32768       0
7       13366  19402   32768       0
```

[Round 4 handoff](disassembly-4.md)
