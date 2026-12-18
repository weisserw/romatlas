# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized state, no baseline or previous checkpoint, no leads consumed. Verification and output pending.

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

Pass evidence and gains are in [the structural decisions](investigation.md#pass-001-structural-decisions). Next phase should review current source, including provisional scene labels and the distinction between standalone no-op returns and duplicated epilogues. The rounded figure does not imply completion.

### Pass 001 final evidence correction

[pass-001a verification](pass-001a-verification.json) is the handoff checkpoint, [map](../maps/pass-001a.json), [source](../generated/pass-001a/game.asm), SHA-256 of map e30203b732deef7f028db0504e942177433941566676bd4bd544b49e12015734. [Overlap correction](pass1/overlap.py) split the 67 bytes also reached by the later ordinary lobby route out of RAM-directed evidence groups. The original map used first-seen provenance for these. All 1294 current regions carry evidence. Counts, code boundaries, execution totals and unknown complement unchanged. Both checkpoints verified byte-identically.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

## Round 1 · commentary in progress

Input pass-001a verified byte-identically, no ready leads consumed or produced in disassembly. Five unresolved returns for later redirect. Output and readability verification pending.

## Round 1 · commentary handoff

[Pass-001a commentary](handoffs/round1-commentary.md) complete for the classified source. No structural edits or lead IDs consumed or produced. [Verification](../commentary/verification.json) rebuilt byte-identically and the [reading copy](../commentary/reading-after.asm) is refreshed. All 1,299 regions reviewed. Five one-byte ambiguities and a house contact loop question pass to redirect. Editorial acceptance pending.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

## Round 1 · redirect in progress

Input pass-001a and round 1 commentary, source verification hashes checked. No incoming ready IDs. Investigate residuals, house retries and collision dispatch label.

## Round 1 · redirect handoff

[Pass-001a redirect](handoffs/round1-redirect.md) unchanged map. [Methods, complement and rejection review](redirect/r1-returns/results.md). Three [ready leads](leads.json) propose one new return at 0x0ACA2 using biased trigger and artificial fetch, collision table evidence correction and 629 new observed starts including that return. Four others blocked on code versus noncode. [Scenarios](scenarios.json) include house retry and THE END tests. No toolkit issues found in [report](toolkit-issues.md). No map changes or additional bytes accepted in redirect.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

## Round 2 · disassembly in progress

Input pass-001a. Review R1-roof-trigger, R1-motion-vectors and R1-coverage from [redirect](handoffs/round1-redirect.md). Output pending.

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

## Round 2 · commentary in progress

Input verified pass-002 from [disassembly](handoffs/round2-disassembly.md). Carry forward reviewed work from pass-001a. No pending ready IDs.

## Round 2 · commentary verified

[Current-source handoff](handoffs/round2-commentary.md) on pass-002. All 1,365 scaffold entries and 1,770 unit records reviewed. Final verify byte-identical and read refreshed. Four unknown bytes persist. No toolkit issues found. Final audit reserved.

## Round 2 · redirect in progress

Pass-002, [current commentary](handoffs/round2-commentary.md) verified. Review four residuals against changed evidence and prior scoped findings. No incoming ready IDs.

## Round 2 · redirect handoff · incomplete

[Pass-002 review](handoffs/round2-redirect.md), [new normalized instruction comparison and rejection review](redirect/r2-boundaries/results.md). Updated four blocked R1-return IDs. No new leads or map changes. No toolkit issues found in [report](toolkit-issues.md).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

## Terminal handoff · round 2 · classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Pass-002](../maps/pass-002.json) remains current. Both store and map validation passed. [Checkpoint](pass-002-verification.json) and [final source audit](../commentary/audit.json) verified byte-identically against the initialized ROM. [Editorial review](../commentary/editorial-audit.md) covers 1,365 regions and 1,770 unit records. [Reading copy](../commentary/reading-after.asm) refreshed. 38,782 code bytes and 223,374 other classified bytes. Observed instruction spans cover 14,627 bytes across 6,757 starts, including artificial tests. [Scenarios](scenarios.json) include THE END after edits. Natural victory and separate credits unverified.

Coordinator reviewed [round 2 reasoning](redirect/r2-boundaries/results.md), [opcode neighborhoods](redirect/r2-boundaries/compare.txt), [literal checks](redirect/r1-returns/check.txt), [indexed reads](redirect/r1-returns/split.txt), [trigger ledger](pass2/check.txt) and source. At 0x0AF18 the matching hotel prefix belongs to the next handler. The actual paired roof callbacks have distinct biased words. At 0x18605 the room pointer stores already return, and apparent references straddle instructions. At 0x1D8A9 the masked direction index and scene field layout defeat the particular split matches. At 0x1F98A both IRQ profiles already return before the separate tile entry. Mixed parity defeats a common even-alignment explanation. These results exclude specific routes only. A standalone return or noncode spacer remains plausible at each byte. No independent discriminating model or productive test remains indicated. Accept terminal incomplete on current evidence.

[Leads](leads.json) verified R1-roof-trigger, R1-motion-vectors and R1-coverage. R1-return-AF08, R1-return-85F5, R1-return-D899 and R1-return-F97A remain individually blocked on role evidence. No ready leads or pending phase work. [Toolkit report](toolkit-issues.md) records no toolkit issues found. [Archive options](../archive-options.json) preserve additional handoffs, decisions and historical commentary notes. Only duplicate historical instruction templates are omitted. No archive operation performed.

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

## Round 3 · commentary and editorial acceptance

[Handoff](handoffs/round3-commentary.md) and [audit](../commentary/audit.json) cover all 1,365 regions and 1,770 units. Classified 262,160 of 262,160 including the four Manual exceptions listed above. Their purpose remains unresolved. No new leads, replay or map changes. Fresh verification matched input SHA-256 96d43e57eefa0703920b35f65ad3293a3e60e7428203ff51a92433c86a94494a and the reading copy was refreshed. No toolkit issues found.

## Round 3 · terminal redirect

[Review](handoffs/round3-redirect.md) confirmed an empty unknown complement, 262,156 evidence-backed bytes and four authorized Manual Data exceptions. Prior role ambiguities remain. Three verified leads, four blocked and none ready. No new proposals or replay.

## Round 3 · coordinator terminal handoff · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](handoffs/round3-disassembly.md) preserved all 1,361 pass-002 regions. The user authorized Manual Data only for physical [offset,length] pairs [[44824,1],[99845,1],[121001,1],[129418,1]]. Those four possible standalone returns or spacers have unknown meaning and no structural proof. Evidence supports the other 262,156 bytes. The [redirect review](handoffs/round3-redirect.md) preserved the four blocked role hypotheses. No ready leads or phase work remain.

The [checkpoint](pass-003-verification.json) rebuilt byte-identically. Store and portable map validation passed. Current, saved, checkpoint and frozen commentary maps have the same SHA-256 recorded in the disassembly handoff. All physical spans match the [review](../commentary/review.json). The [strict audit](../commentary/audit.json) passed 1,365 regions and 1,770 units. [Final source verification](../commentary/verification.json) matched the unchanged input. The [reading copy](../commentary/reading-after.asm) matches current source. [Archive options](../archive-options.json) retain the fallback record and all additional conclusions. Only historical instruction copies are omitted. No archive or publication performed. [No toolkit issues found](toolkit-issues.md).
