# Investigation ledger

Pass 002 supersedes the first pass for the two corrected inline pairs.

## Pass 001 structural review

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

No incoming leads. [Verified checkpoint](pass-001-verification.json), [baseline](baseline-verification.json), [routes](scenarios.json). All counts code/data/unknown, physical file intervals half-open in hex.

|Unit|Interval|Counts|
|---|---|---|
|Header|0–10|0/16/0|
|PRG0|10–2010|3494/4698/0|
|PRG1|2010–4010|7090/1102/0|
|PRG2|4010–6010|3689/4503/0|
|PRG3|6010–8010|3666/4526/0|
|CHR0|8010–A010|0/8192/0|
|CHR1|A010–C010|0/8192/0|
|CHR2|C010–E010|0/8192/0|
|CHR3|E010–10010|0/8192/0|

CPU hex addresses below map to file by subtracting 7FF0. Mapper 3 switches patterns only. All PRG views [0,1,2,3]. [Flow](flow.py) and [annotator](map1.py) document first-pass procedure only, do not rerun over later maps. [Candidate listing](r1.asm) includes alternate paths and pre-review gaps. The saved map supersedes this listing.

* Vectors FC24 SEI/CLD, PPU warmup, page clear then idle, FC74 saves registers and runs per-frame calls ending RTI, FCC9 immediate RTI. Static discover_context first page of 1000 exposed unresolved 8144 and speculative fallthrough. Bounded decode traversal follows direct successors and JSR returns except 812E. That dispatcher doubles A, uses stacked return plus one and two to load a word and jumps through $02. Twenty inline arrays in flow.py terminate against coherent handlers, including 18 indexed by $4C,X (parallel 18-state remap A3B1), scene hierarchy $18/$19 and match phases. Targets corroborated by shared state updates, nested dispatch and convergent tails, not treated as observed. FE15 eighth handler BDE9 verified also in trophy trace.
* Pruned false fallthrough at 8A37 (Y=13 then increments, palette pointers), B4C9 and C327 (constant flags and lookup consumers), B6FC (AC=0 case increment, four-value masked lookup). E51A targets E550 inside JMP E992 operand, decoding into KIL. No viable new path established. BIT skip pairs at BD3C/46/7E, C579/650/7C0/7C3 deliberately consume alternate instruction bytes while preserving result or carry. Primary assembly uses BIT where applicable. Alternate entries readable in candidate listing.
* Four isolated static slices documented directly in map. A408 mirrors A397, E690 reproduces E63B advance before indexed stream read, E6F1 fills missing comparison with both branches into corresponding handler chain, F61C is middle advance trampoline of process/advance/finish group. No natural invocation asserted. Short E690 and F61C are weaker inferences but exact consumer contracts plus neighboring matching paths and boundaries support code.
* Gap inspection paired indexed operand sources with bounded data islands. Larger groups checked for pointer origins, command repetition, terminators and conflicting execution. 82DA directory addresses PPU streams in CFD7–E189 block, 8363 and 8A37 use buffered tile/palette routines. 8EED–9B37 includes repeated sprite records, portrait and name streams. EA8D–F574 includes sound patterns, F74B descriptors and F800 DMC storage follow separately. FC00 records supply 4010–13, $E0 maps to F800. Remaining grouped lookup formats deliberately coarse. Each CHR half-bank has empty edge tiles and 248–255 distinct 16-byte patterns. No claim every tile displayed.
* Sampled aggregate instruction starts [Set](set.json) and [San Diego](bump.json) together 1556 starts, 3178 bytes. Artificial [setup](setup.json), [court](play.json), [end](end.json) together 2253 starts, 4744 bytes. Union 2630 starts, 5506 bytes, all in static graph. No additional structural gain. Trace detail discarded by design, no aggregate drops. All annotations Static. Password comparison BD26 and stage CD yielded Australia. 8D83 checks 0481, 8CEA winner 0495, CE increments to three before CD check, enabling normal result handlers after simulated wins. No claim of legitimate wins.

### Redirect 001 on pass-001

[Review](redirect/r1/review.md) and [audit results](redirect/r1/results.txt). Unknown complement still empty. R1-C1 and R1-C2 propose four bytes from Code to Data in PRG1, pending disassembly. No accepted changes. Per-unit counts and evidence above unchanged.

## Pass 002 — correction review

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Fixed PRG [0,1,2,3]. Checked ROM seams and [instruction listing](r1.asm) against [dispatch and target audit](redirect/r1/results.txt). No independent branch, dispatch or sampled execution supports either alternate decode. Half-open intervals.

* R1-C1 verified. File 2F4E–2F50, CPU AF3E–AF40. LDA #0 and STA $04C1 retain Z=1 through BEQ AF65. AF40 starts the independent AEC2 slot 3 handler. B657 masks one bit, B677/B687 cancel the side XOR and B1F8 toggles one bit, so $049C supplies 0/1 to AF11 and AF86. Both loads feed 8308. Direct file check at 03B5 confirms IDs 21/22 select 85CC/85D5 with separate FF ends. RulingTemplatePair replaces the spurious AND.
* R1-C2 verified. File 3866–3868, CPU B856–B858. 9ED4 descending X=3..0 and 9FC9 slots 6/7 supply A177/A198 calls. B841 halves X into Y, unchanged by A139. B851 reads 08/0A so B854 always branches to B879, indexing two adjacent counter pairs at 0568 and 056A. PHP/ASL would unbalance the return stack. B757 independently calls B858. CounterHitIndices replaces both instructions.

[Map edits](map2.py) split IDs 73 and 109. Only these four roles changed. Keep [leads](leads.json) closed unless conflicting flow or index evidence appears. [Scenarios](scenarios.json) cover progression through the terminal sequence with shortcuts. No replay, new RAM edits or natural reachability claims. Prior static review of adjacent dispatch and other indexed seams stands.

Internal coverage checked bytewise across 194 Static regions, no overlap or gaps. Code/data/unknown totals 17935/47617/0. Header 0/16/0, PRG0 3494/4698/0, PRG1 7086/1106/0, PRG2 3689/4503/0, PRG3 3666/4526/0, CHR0–3 each 0/8192/0. map.validate passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA-256 a3b50d725a527cff2779aae6ce1e7967a2ddb066410a88bb8ab10caf454a9890. [Byte-identical verification](pass-002-verification.json) matches original ROM SHA-256 49ee253ff8092cd1e0924806a6e06c98f44457d462b7ff3ed1c3d9baa9751d07. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
