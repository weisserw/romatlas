# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly — incomplete
ROM classification: 82.30% (107889 / 131088 bytes classified; 23199 bytes unknown).
Code 29879 (11182 observed including artificial, 18697 static), other classified 78010. Header 16/16. Effective 8 KiB physical PRG index classified/unknown below.

- 00  8192/0
- 01  8192/0
- 02  8192/0
- 03  8192/0
- 04  6611/1581
- 05  8111/81
- 06  3177/5015
- 07  4802/3390
- 08  8157/35
- 09  4547/3645
- 10  8165/27
- 11  4547/3645
- 12  8165/27
- 13  4547/3645
- 14  6923/1269
- 15  7353/839

Exact half-open file gaps in r1-unknown.json. No initial leads. Inspect and baseline passed. Internal state validated and exported. pass-001 byte-identical, see pass-001-verification.json and ../generated/pass-001. Evidence in scenarios.json, gameplay.md, ../traces and investigation.md. No toolkit issues found, see [toolkit report](toolkit-issues.md).

Next investigate indirect object dispatch in 16 KiB banks 4–6 between $A800 and $AD5B, plus bank 3 scene dispatch and script/code boundaries before $96FD and after $A0ED. Fixed gap near $C2A4 needs caller and layout review. Do not treat failed 7-3 boss spawn as absence.

### R1 evidence and limits

Bank numbers in prose here are 16 KiB UxROM selectors. Fixed entry vectors point to $C000 (SEI, PPU setup, RAM clear) and $C154 (save A, OAM DMA, signal, RTI). Slots are 2b,2b+1,14,15. map1.py uses analysis.discover_context static batches from vectors, scene contracts and traced control transfers. Root $8F80 follows fixed $FFB0 bank-1 call. $FDC7 normalizes low scenes to index ten, uses paired $FE05 targets and $FE19 selectors. Static closure adds direct targets and sequential continuations including normal JSR returns. Fixed-bank calls into switched slots require separate roots. Copies in banks 4–6 match from $9C00 through $BC27 and share call sites and stage entrypoints. Static views are representative mapping contexts, with no execution claim. Observed requires both coverage and matching CPU context. Traces have intentionally zero detail retention, no aggregate drops. An exploratory timed-out probe was discarded before fresh replay. Sorted trace contributions in r1-gains.txt count unique physical opcode starts added in filename order, not chronological gains.

After candidate review removed spurious fallthrough from forced branches at bank 2 $92B8, $9741 and fixed $C88C. $A138/$A3B0 BIT skip idioms overlap alternate entries, retained nonoverlapping alternate path. $A464 pulls the JSR return to select an inline LE word so $A1AE and $A23E begin data. Static traversal diagnostics concerned unresolved indirect targets. See map1.py and apply1.py for exact boundaries, contextual comparison and checks. These scripts describe initial pass on empty store only. Scratch candidates are not needed for resumption.

$F29F derives world pair, $F39E selects bank, $FACA indexes 22 descriptors at $FC53 with page count at +4. $8582 bank 2 clears stage when $17/$0E both zero, hence assisted stage recipe. $9E00 uses $04FD delay, advances $0F and selects ending via $10/$11. See scenarios for observed results. Generic stage data before shared engine and after queue writer $B672 identified from packed tile grids, repeated event structures, $FB46 pointer loads and bank-4 $9BA0 pointers, not claiming full schema. Audio region after $A476 indirect jump has envelope pairs and repeated command streams, checked apparent call patterns in context. Bank 3 $97C1 text matches frames, letter A=$80. Tile and uniform areas checked against execution. No natural reachability inferred for assisted observations.

## R2 disassembly complete — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All 1233 regions carry evidence. 45352 code bytes and 85736 other bytes. Observed primary code covers 12195 bytes including assisted runs. 33157 code bytes are Static. No gaps or overlaps in physical partition.

| Physical 8 KiB | Code | Other | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 61 | 8131 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 4233 | 3959 | 0 |
| 5 | 1045 | 7147 | 0 |
| 6 | 3331 | 4861 | 0 |
| 7 | 3027 | 5165 | 0 |
| 8 | 1003 | 7189 | 0 |
| 9 | 5259 | 2933 | 0 |
| 10 | 1003 | 7189 | 0 |
| 11 | 5259 | 2933 | 0 |
| 12 | 1003 | 7189 | 0 |
| 13 | 5259 | 2933 | 0 |
| 14 | 7770 | 422 | 0 |
| 15 | 7099 | 1093 | 0 |

Verified from pass-001. [Exact intervals](redirect/r1a/ledger.json) and [contracts](redirect/r1a/handoff.md) retained. Rechecked probe.py against original state (now pass-001-state.json), then independently scanned boundaries, direct transfers within known contexts, new fallthroughs and vector words with [verify2.py](verify2.py). New paths have no direct ROM stores. [apply2.py](apply2.py) records the edits. Use 16 KiB selector b with slots 2b,2b+1,14,15. Fixed static views use selector 2. Verified leads need no further review absent conflicting evidence.

- R1-2 verified. 556 ordinary code bytes, 2 BIT prefixes and 1104 data. Confirmed paired PPU contracts and $A248 vector to $A321, both alternate branch entries preserved.
- R1-3 verified. 4521 code and 3884 data. All three vector runs agree with instruction starts. $B11C uses $8E2D to advance stream pointer after header and payload. FF checks passed.
- R1-4 verified. 9450 code and 1574 data. All three copies match. $FE80 restores stage before $9C37. $B65A saves X before active-slot transfer and $B667 restores it. 21 slots at $BB18 split from existing object data.
- R1-7 verified. 944 code and 1164 data. Confirmed doubled $0500/$CB vector reads and targets, PPU siblings and $FB7D/$FB8C pointer producer and consumer.

The short $90FF row in selector 2 has low bits 5 throughout. Fixed $EEC6 has step-eight and signed rows. $FFF0 is a packed trailer between signature and vectors. No clear consumer or crossing flow for these, so retained as generic data. Other mixed lookup spans use indexed operand references and neighboring code boundaries without claiming every element is read.

Reused [scenarios](scenarios.json) including ordinary menu and play, assisted bosses and ending, credits, title, lives and wheel. Redirect captures add 447 opcode starts covering 1015 bytes with matching context and no aggregate drops. Alternate LDA $74 at 2:$A3B1 remains assisted observed in evidence, its two bytes now operands of Static BIT. No new gameplay run. Bonus supersedes earlier deferral. Additional bosses and continue lack a distinct unresolved structural question. Forced lives and title instability limits route claims. Full natural reachability and precise selection of every vector remain open.

[pass-002 verification](pass-002-verification.json) confirms byte-identical rebuild and validated map e3e086d7. Empty generation diagnostics. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next worker should review full generated/pass-002/game.asm, especially alternate ADC #4 at SkipPitchAdd+1 and LDA $74 at SkipVolumeLoad+1. Commentary verification pending.
