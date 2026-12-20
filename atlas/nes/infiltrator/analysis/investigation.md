# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

All 1,186 internal regions carry structural evidence. 18,940 code bytes, 243,218 non-code bytes. Accepted instruction coverage 2,923 unique opcode addresses spanning 5,947 bytes, of which 3,578 have ordinary input evidence and 2,369 only debugger-assisted evidence in the retained sample. Other code is static. No editorial review claimed.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| 0 |1748|6444|8192|0|838|
| 1 |0|8192|8192|0|0|
| 2 |5819|2373|8192|0|1803|
| 3, 4 each |0|8192|8192|0|0|
| 5 |6431|1760|8191|1|1680|
| 6 through 13 each |0|8192|8192|0|0|
| 14 |2586|5605|8191|1|0|
| 15 |2356|5836|8192|0|1626|
| CHR 0 through 15 each |0|8192|8192|0|0|
| iNES header |0|16|16|0|0|

No incoming lead IDs. Baseline verified once. [Scenarios](scenarios.json) cover normal menu, password entry, base movement and inventory. Assisted experiments cover three bases across the two types of evidence, initial and final cockpit, successful landing, hero portrait and final taunt. Direct scheduled tasks bypass objectives. No proof of natural victory. Trace detail drops expected at capacity zero. All saved context sets match summary counts with no aggregate drops or budget stops. [Vector discovery](d1/vectors.json) and [control traversal](d1/static.py) inform [annotations](d1/annotate.py). Scripts document original pass, do not replay annotation against populated state.

One missing feature, no confirmed or suspected bugs. [NES-01](toolkit-issues.md) blocks physical $C00F and $1C010, two halves of ADC #1 at $BFFF in [4/6/7,5,14,15]. See [reproducer](d1/split.py), run in an empty map session. Keep both unknown. Redirect should review representation support, not infer data from an operand or count a raw emission. More gameplay cannot change this physical discontinuity.

Internal map.validate and stock validation passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. [State](state.json), [checkpoint map](../maps/pass-001.json), [generated assembly](../generated/pass-001/game.asm). Ready for full commentary. Scratch 6.7 MiB, free 23 GiB at handoff.

### Structural review

Reset configures the PPU and stack then lives at $F771. NMI saves registers, runs ($05D7), pumps $FE2D tasks and returns by RTI. IRQ acknowledges APU state. Discovery on those roots with the observed initial bank layout visited 30 candidates under budget 500. Static continuation used the $F68C paired R6/R7 mapper writes from $F600/$F618/$F626 (title 0,1), $F650 (flight 2,3) and $F634 (ground 4,5 with R6 replaced by 6 or 7 on later missions). Fixed routines keep unknown switch slots when immaterial. The five unresolved cross-bank entries printed by static.py correspond exactly to these scheduled task words, seeded separately. All observed main CPU aliases checked against physical offsets, coverage restricted to saved traces. No coverage derived from inferred successors.

Paired address loads, $FE89 registration in $804A flight loop, task state writes and cooperative yields through $FEDA and $FF13 justify handler flow. Additional action lists at file $4570, $1C0B1 and $1C529 lead to matched toggle/task handlers, interaction checks and item-specific updates. Ground $A6D1 paired loads dispatch three animations looping through $A23E. Other static islands have coherent routines, including APU envelopes ending with task retirement, ground message setup using $CD79 and descriptor pointers, stack dispatch $F774, stream initialization $F7AB and scheduler loop $F69F. These contracts do not prove natural selection. $FF20 rewrites saved returns around inline words. Other stack consumers include flight $8B3A (four bytes), $FC8F (coordinates and zero terminated string), $F9BA (palette and negative stop), title $871C (screen word). Reviewed gaps with d1/gaps.py and d1/audit.py. No overlapping decodes, only unofficial instruction flagged was observed $8939 in bank 0. Lookup references, repeated streams, terminated strings, room records and sprite arrays separate remaining data from code. Uniform FF tails and entire FF pages checked against flow. Broad graphics and audio groupings leave internal formats provisional.

$BFF0 saves Y and computes a horizontal distance against slot $F3. Carry skips negation at $BFFA to $C001. Both paths compare against $18. Vertical counterpart repeats negation including the contiguous ADC #1 at $C010 and compares against $0C. Thus the split operand is in fixed bank 14. Linear physical decoding instead consumes the $03 mission field from bank 6 and does not describe this CPU view. No supported Code annotation yet. See NES-01. No other material code/data gaps identified. All gameplay patches, including the superseded task-clear attempt, are recorded in scenarios.json.

## Round 1 redirect — pass-001, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Exact complement, rejection review and behavior](redirect/r1/review.md) · [evidence](redirect/r1/evidence.txt) · [leads](leads.json) · [scenarios](scenarios.json). No lead IDs added or updated, none ready. Proposed and accepted zero bytes. Same map 8c74766d8d3b and verified source b3e4749235b9. Checked linked views against the validator, beyond previous length tests. Both physical $C00F and $1C010 form one static ADC in [4/6/7,5,14,15]. One missing feature [NES-01](toolkit-issues.md) blocks both. No confirmed or suspected bugs. No further supported classification method identified.

Revised launch timing and outbound selectors exposed middle radio and tactical map, final outbound controls and combat, all assisted. New accepted addresses already in Code. Prior disassembly coverage remains a separate sample. Resolved shared sound tail and radio reply grouping. No pending experiment. Coordinator rejection review required. Free 23 GiB, scratch 7.4 MiB.

## Round 2 disassembly — pass-002

[Exact changes, evidence and verification](d2/report.md). User exception adds Manual Data at $C00F and $1C010, one byte each in PRG banks 5 and 14. Static ADC interpretation preserved. Each PRG bank 8192/8192, each CHR page 1024/1024 and header 16/16. No unknown bytes, lead changes or new execution evidence. [Byte-identical checkpoint](pass-002-verification.json).
