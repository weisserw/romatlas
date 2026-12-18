# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · disassembly handoff · incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Home Alone 2 Lost in New York, mapper 4. Both [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validate and rebuild byte-identically. Current internal [state](state.json) and [portable checkpoint](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). Map SHA-256 5662ed0866c093029a5cf44bc0c8aac6ca87f5f20c7dffa989c6e7e861bef3e9. Input SHA-256 matches workspace. 1293 evidence-bearing annotations, 89 labels. Full source commentary and editorial review pending. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Physical storage|Code|Data incl. CHR|Unknown|Fetched instruction bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG00|2706|5486|0|519|
|PRG01|3410|4782|0|161|
|PRG02|0|8192|0|0|
|PRG03|0|8192|0|0|
|PRG04|382|7810|0|257|
|PRG05|4537|3653|2|374|
|PRG06|3107|5085|0|1482|
|PRG07|2266|5926|0|378|
|PRG08|3361|4831|0|247|
|PRG09|0|8192|0|0|
|PRG10|2890|5302|0|1293|
|PRG11|95|8097|0|45|
|PRG12|2857|5334|1|1640|
|PRG13|0|8192|0|0|
|PRG14|6304|1887|1|3634|
|PRG15|6866|1325|1|3260|
|CHR00|0|8192|0|0|
|CHR01|0|8192|0|0|
|CHR02|0|8192|0|0|
|CHR03|0|8192|0|0|
|CHR04|0|8192|0|0|
|CHR05|0|8192|0|0|
|CHR06|0|8192|0|0|
|CHR07|0|8192|0|0|
|CHR08|0|8192|0|0|
|CHR09|0|8192|0|0|
|CHR10|0|8192|0|0|
|CHR11|0|8192|0|0|
|CHR12|0|8192|0|0|
|CHR13|0|8192|0|0|
|CHR14|0|8192|0|0|
|CHR15|0|8192|0|0|
|Total|38781|223374|5|13290|

Physical counts include header. Execution comprises 6128 distinct physical instruction starts and 13290 bytes with operands across the selected windows, including 4909 normal-input starts (10519 bytes) and 1219 additional artificial-only starts. 17396 total classified instruction starts. No reachability assertion for static-only routines. Context changes, including transient mixed slots, remain in the [scenario traces](scenarios.json). Code views omit unrelated switchable slots for fixed code. RAM execution omitted from ROM counts.

Remaining file offsets 0x0ACA2, 0x0AF18, 0x18605, 0x1D8A9, 0x1F98A, each length one. See [investigation](investigation.md) for the scope of the RTS ambiguity and [gameplay](gameplay.md) for routes. No raw export bytes counted.

### Pass 001 structural decisions

* [Vector-only discovery](pass1/vectors.json) seeded by [vectors.py](pass1/vectors.py), 14 starts, no budget truncation. Writes to MMC3 stop automatic propagation. $C447 doubles the scene pair, programs $86/$87 and maintains fixed slots. [Local control flow](pass1/graph.py), [root contracts](pass1/roots.py), [candidate-to-region conversion](pass1/map1.py) and [opcode logic](pass1/util.py) document the comparison against contextual roots. Rerun graph.py from workspace root for a read-only inventory, not the historical annotation or capture scripts. Direct targets, sequential edges and known inline continuation lengths expand root contracts. $DF70 BPL exhausts descending index then BMI is unconditional. Fixed-bank calls to low ROM use matching bank-select wrappers, $0520 targets are RAM. $E794/$E79B/$E7A0 and $E7B9 manipulate JSR return for actor records, $E867 resumes at end. Direct traversal into descriptors produced invalid and conflicting candidates and was rejected.
* $F9E2 uses 9-byte descriptors, initial address minus one followed by two exact callback words, each with own 16 KiB selector. [Hotel](pass1/jump.ram), [street](pass1/streetAction.ram), [house](pass1/houseAction.ram) and [roof](pass1/parkAction.ram) have $C7/$C8 pointers to $96BB, $AABA, $907A and $A03F. $E3AE subtracts two from actor ID, doubles and indirect-jumps with synthetic return. Repeated three fixed handlers then local actor routines bounded by matching flag arrays support static actor code. $C0A2 onward selects sound pair 10/11. Effect data interleaving at $8C08-$90A6 resolved by $4000-$400F writes, lookup reads, continuation assignments to $04A2/3 via $8665 and sibling paths. $E9C1 and $0640 supply an indirect callback interpreter. Distinct redraw scripts in each gameplay pair point to parallel dispatchers and local helpers.
* [Gap inspection](pass1/check.py), [long decodes](pass1/scan.py), [cross-reference check](pass1/xray.py), [samples](pass1/sample.py) and [boundary audit](pass1/audit.py) were used during refinement. Generic PRG data retained only after inspection of neighboring code, patterns and candidate references. In pair 1 the apparent long decodes are repeated tile arrangements and runs, in pair 5 many note events look like control opcodes, in pair 6 apparent JSR/JMP signatures recur in the same position in actor tuples. The pattern assumption does not establish an exact schema or prove every byte displayed. [Annotation script](pass1/map1.py) records individual data evidence. Physical CHR storage bounded by header and pattern ROM geometry. No PRG execution inferred from RAM fetches.
* [Context records](scenarios.json) in first-appearance accounting order give 4758 initial normal starts, then 219 street, 142 house, 165 roof, 179 portrait, 291 tree, 151 escape, 35 memorial, 38 game over, 120 late hotel and 30 family additional unique starts. The two ordinary routes union to 4909. Ordinary-input provenance takes priority over artificial reachability where they overlap. Further control permutations have low value for the five residual bytes.
* Remaining $60 positions in pairs 2 ($AC92,$AF08), 6 ($85F5), 7 ($D899,$F97A) end repeated return sequences. [RTS boundary survey](pass1/rt.py) distinguishes JMP/RTS templates recurring in matched actor and cinematic handlers, and the separately proven $8564 audio no-op with immediate low/high registration. Here preceding returns already end their routines. No unambiguous absolute entry reference or natural execution was found. Coincident little-endian value $D899 at $EE02 crosses instructions. Investigate indirect low/high or biased references, repeated dead return conventions, actor handler ordering and duplicate routine templates before concluding whether these are alternate no-op callbacks, redundant epilogues or noncode. A bare legal return is insufficient. No incoming redirect lead to close or repeat.

### Pass 001 final evidence correction

[pass-001a verification](pass-001a-verification.json) is the handoff checkpoint, [map](../maps/pass-001a.json), [source](../generated/pass-001a/game.asm), SHA-256 of map e30203b732deef7f028db0504e942177433941566676bd4bd544b49e12015734. [Overlap correction](pass1/overlap.py) split the 67 bytes also reached by the later ordinary lobby route out of RAM-directed evidence groups. The original map used first-seen provenance for these. All 1294 current regions carry evidence. Counts, code boundaries, execution totals and unknown complement unchanged. Both checkpoints verified byte-identically.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

## Round 1 · redirect handoff

[Pass-001a redirect](handoffs/round1-redirect.md) unchanged map. [Methods, complement and rejection review](redirect/r1-returns/results.md). Three [ready leads](leads.json) propose one new return at 0x0ACA2 using biased trigger and artificial fetch, collision table evidence correction and 629 new observed starts including that return. Four others blocked on code versus noncode. [Scenarios](scenarios.json) include house retry and THE END tests. No toolkit issues found in [report](toolkit-issues.md). No map changes or additional bytes accepted in redirect.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

## Round 2 · pass-002 disassembly handoff · incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Input pass-001a](../maps/pass-001a.json) through [independent audit](pass2/verify.py), [RPC application](pass2/apply.py), [internal recount](pass2/count.py) and [output](pass2/check.txt). [State](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-002.json) agree, SHA-256 aa9b428918101a7632aa2aaa2c533d31fc019a690dddf460a81bd9e2c66618f0. Validation passed and [generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). All 1,361 regions have evidence, 94 map labels. Current source commentary and editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

* R1-roof-trigger verified. [Room RAM](pass1/parkAction.ram) at $C5 and [paired tests](redirect/r1-returns/results.md#roof-trigger-proof) confirm the $B148 row directory in [4,5,14,15]. The six words terminate at the first row. Three 16-word rows terminate at the first list. All 13 distinct pointed lists parse by count and X-only prefix. Every biased callback lands at an instruction boundary including newly supported file 0x0ACA2. Two extra $FFs ($B1D5, $B1ED) remain generic within the data block. At page (2,5) the $B1FC list ends precisely at $B20F. $B203/$B207 supply $AC91/$AC90 to the $E32C RTS. Each selected return has its own artificial fetch and stacked $E32D continuation. +1 code, neighbor corrected.
* R1-motion-vectors verified. [Source](../commentary/source/game.asm) ResolveActorMotion combines 0/3/6 and 0/1/2 then doubles. Nine distinct fixed-bank instruction starts at the targets of $CA89..$CA9A, $CBAF indirect dispatch and $CA84 two pops to restore mapping confirm collision sweeps. Renamed former ID 74 MotionSweepVectors. No boundary change.
* R1-coverage verified. Recomputed [additional](redirect/r1-returns/additional.json) independently from all ten trace summaries and contexts. All artificial, positive hits, no aggregate drops, zero detail capacity. CPU aliases and bank translation checked through operands. Split 32 affected static input regions as needed. +629 observed starts, 1,337 bytes including the new return once. 6,757 of 17,397 starts observed, 4,909 ordinary (10,519 bytes) and 1,848 artificial-only (4,108 bytes). All three [leads](leads.json) closed, no unchanged retries needed.

Reused [routes](scenarios.json) covering hotel, street, house, rooftop, tree and terminal presentations including artificial THE END and Start to Game Over. No natural victory or separate credits demonstrated. Further play lacks a discriminating route to the four remaining one-byte $60s at 0x0AF18, 0x18605, 0x1D8A9, 0x1F98A. [Prior scoped review](redirect/r1-returns/results.md#remaining-rejections) still applies. None occurs in the new directory parse or trace delta. No direct PC forcing. A transformed selector or matched independent routine contract would change this assessment. Next [commentary handoff](handoffs/round2-disassembly.md).

|Physical|Code|Data|Classified|Unknown|Fetched incl. operands|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG00|2706|5486|8192|0|519|
|PRG01|3410|4782|8192|0|161|
|PRG02|0|8192|8192|0|0|
|PRG03|0|8192|8192|0|0|
|PRG04|382|7810|8192|0|257|
|PRG05|4538|3653|8191|1|454|
|PRG06|3107|5085|8192|0|1553|
|PRG07|2266|5926|8192|0|378|
|PRG08|3361|4831|8192|0|309|
|PRG09|0|8192|8192|0|0|
|PRG10|2890|5302|8192|0|1293|
|PRG11|95|8097|8192|0|45|
|PRG12|2857|5334|8191|1|1711|
|PRG13|0|8192|8192|0|0|
|PRG14|6304|1887|8191|1|4574|
|PRG15|6866|1325|8191|1|3373|
|CHR00|0|8192|8192|0|0|
|CHR01|0|8192|8192|0|0|
|CHR02|0|8192|8192|0|0|
|CHR03|0|8192|8192|0|0|
|CHR04|0|8192|8192|0|0|
|CHR05|0|8192|8192|0|0|
|CHR06|0|8192|8192|0|0|
|CHR07|0|8192|8192|0|0|
|CHR08|0|8192|8192|0|0|
|CHR09|0|8192|8192|0|0|
|CHR10|0|8192|8192|0|0|
|CHR11|0|8192|8192|0|0|
|CHR12|0|8192|8192|0|0|
|CHR13|0|8192|8192|0|0|
|CHR14|0|8192|8192|0|0|
|CHR15|0|8192|8192|0|0|
|Total|38782|223374|262156|4|14627|

## Round 2 · redirect handoff · incomplete

[Pass-002 review](handoffs/round2-redirect.md), [new normalized instruction comparison and rejection review](redirect/r2-boundaries/results.md). Updated four blocked R1-return IDs. No new leads or map changes. No toolkit issues found in [report](toolkit-issues.md).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

## Round 3 · pass-003 disassembly · user-authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before mutation, the loaded internal map matched pass-002 and current.json. Its entire physical complement (header included) was exactly [[44824,1],[99845,1],[121001,1],[129418,1]], four bytes within the ten-byte limit. The user explicitly authorized generic Data of unknown meaning for these four bytes only. map.annotate recorded Manual provenance, confidence 0.0, IDs 1405–1408. The 262,156 evidence-backed bytes remain unchanged. The four exceptions carry no structural or reachability proof.

|Physical half-open range|PRG|CPU alias|Prior ambiguity at each $60|
|---|---|---|---|
|[0x0AF18,0x0AF19)|05|$AF08|The roof actor vector targets the following handler.|
|[0x18605,0x18606)|12|$85F5|The room pointer stores already return at $85F4.|
|[0x1D8A9,0x1D8AA)|14|$D899|The masked index and scene field spacing exclude proposed dispatches.|
|[0x1F98A,0x1F98B)|15|$F97A|Both IRQ paths already return before the separate tile routine.|

A standalone RTS or a spacer remains possible for each byte. See the [prior review](redirect/r2-boundaries/results.md) for effective slots and constraints. [Leads](leads.json) R1-return-AF08, R1-return-85F5, R1-return-D899 and R1-return-F97A remain blocked as role hypotheses. R1-roof-trigger, R1-motion-vectors and R1-coverage remain verified. No ready leads, new research or replay. [Scenarios](scenarios.json) and execution coverage remain unchanged at 6,757 observed starts spanning 14,627 bytes including artificial tests.

map.validate passed before and after edits. Saved state, current export and [pass-003](../maps/pass-003.json) agree. [Checkpoint verification](pass-003-verification.json) passed validation and byte-identical rebuild in generated/pass-003. Map SHA-256 8f52c8a7fb18152f1f3d41d6f0a0bb38b1e69bbfec3fa3955bd944889f20181e. ROM SHA-256 96d43e57eefa0703920b35f65ad3293a3e60e7428203ff51a92433c86a94494a. [Toolkit report](toolkit-issues.md) records no toolkit issues found. Next phase is current-source commentary and verification.

|Physical|Code|Other proven|Manual exception|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG00|2706|5486|0|8192|0|
|PRG01|3410|4782|0|8192|0|
|PRG02|0|8192|0|8192|0|
|PRG03|0|8192|0|8192|0|
|PRG04|382|7810|0|8192|0|
|PRG05|4538|3653|1|8192|0|
|PRG06|3107|5085|0|8192|0|
|PRG07|2266|5926|0|8192|0|
|PRG08|3361|4831|0|8192|0|
|PRG09|0|8192|0|8192|0|
|PRG10|2890|5302|0|8192|0|
|PRG11|95|8097|0|8192|0|
|PRG12|2857|5334|1|8192|0|
|PRG13|0|8192|0|8192|0|
|PRG14|6304|1887|1|8192|0|
|PRG15|6866|1325|1|8192|0|
|CHR00|0|8192|0|8192|0|
|CHR01|0|8192|0|8192|0|
|CHR02|0|8192|0|8192|0|
|CHR03|0|8192|0|8192|0|
|CHR04|0|8192|0|8192|0|
|CHR05|0|8192|0|8192|0|
|CHR06|0|8192|0|8192|0|
|CHR07|0|8192|0|8192|0|
|CHR08|0|8192|0|8192|0|
|CHR09|0|8192|0|8192|0|
|CHR10|0|8192|0|8192|0|
|CHR11|0|8192|0|8192|0|
|CHR12|0|8192|0|8192|0|
|CHR13|0|8192|0|8192|0|
|CHR14|0|8192|0|8192|0|
|CHR15|0|8192|0|8192|0|
|Total|38782|223374|4|262160|0|

[Retained disassembly handoff](handoffs/round3-disassembly.md)

## Round 3 · terminal redirect

[Review](handoffs/round3-redirect.md) confirmed an empty unknown complement, 262,156 evidence-backed bytes and four authorized Manual Data exceptions. Prior role ambiguities remain. Three verified leads, four blocked and none ready. No new proposals or replay.
