# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly — incomplete
ROM classification: 59.76% (156662 / 262160 bytes classified; 105498 bytes unknown).

Code 23537, data including header and CHR 133125. All 925 annotations have structural evidence. Editorial review pending. [Half-open unknown offsets](r1gaps.json).

PRG bank | code | data | classified | unknown
---|---:|---:|---:|---:
0 | 0 | 179 | 179 | 8013
1 | 0 | 99 | 99 | 8093
2 | 650 | 0 | 650 | 7542
3 | 0 | 175 | 175 | 8017
4 | 334 | 13 | 347 | 7845
5 | 194 | 157 | 351 | 7841
6 | 216 | 64 | 280 | 7912
7 | 0 | 409 | 409 | 7783
8 | 0 | 308 | 308 | 7884
9 | 3367 | 12 | 3379 | 4813
10 | 0 | 104 | 104 | 8088
11 | 2918 | 154 | 3072 | 5120
12 | 3010 | 146 | 3156 | 5036
13 | 1304 | 38 | 1342 | 6850
14 | 6611 | 23 | 6634 | 1558
15 | 4933 | 156 | 5089 | 3103

Header 16/16 data. Each CHR 8 KiB block 0–15 has 8192 image bytes, zero unknown. MMC3 PPU pattern space, tile plane organization and CHR selectors. PRG suffixes use uniform FF to bank edge after checking preceding bytes, code references and coverage. Specific fill purpose unresolved except vector gap.

No input leads. [Scenarios](scenarios.json), [gameplay](gameplay.md), [trace](r1trace.json), [physical roots](r1roots.json) and [analysis](r1class.py). Roots retain one accepted view per physical opcode, preferring controller-only. 4934 unique observed starts, 11250 code bytes. 8011 trace keys include artificial overlap. Trace ring deliberately zero, 377043 detailed entries dropped, no aggregate loss. Initial 100-frame trace timed out at frame 3 and was reset and cleared before routes. Later samples completed. Replay from routes with r1.py helpers, named snapshots session-local.

Static discovery from reset E54A, NMI E6E6 and IRQ E712 at initial [0,1,14,15] produced 14/8/6 candidates respectively, stops at mapper writes or indirect dispatch. Local bounded direct flow from vectors and accepted fetches follows branches, calls, normal returns and jumps, stops at indirects, no conflicting instruction overlaps. Reset writes C0 at $8000 then selects R6=11 via EAFA. R7 writes via EAE7 select A000 using A, CHR routines preserve bit 6. Fixed [14,?,11,15] thereafter. FF16 controller handler called at physical 1D9C0. Static annotations do not establish execution.

E5F1 reads CE66 in bank 11 to map $0308 to $0309. E654 increments $030A then reads pointer at E677+2*selector, negative stage terminates. Mission 5 uses 0A/0B/0C, mission 2 uses 04/07. $0130 bit 4 gates Select at 89CD and E2D4, setting $030C. Representative combat, skip, alternate mission and ending sampled. Further repetition showed diminishing gains. Redirect should examine bank 0–5 recurring small-valued blocks and mixed bank tails (separate embedded routines), pointer streams in 7/10 and indirect handlers in 6/12/13. Need consumer boundaries and effective switch context beyond direct paths. No claim every stage or credits reached.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. Corrected pre-switch C000 uncertainty in EAFA routine and flag reference, internal validation and [pass-001b verification](pass-001b-verification.json) successful, byte-identical. [Map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active
Input pass-001b. No lead IDs consumed or produced in disassembly.

## Round 1 commentary — current source complete
Input and output pass-001b unchanged. ROM classification: 59.76% (156662 / 262160 bytes classified; 105498 bytes unknown). [Assessment](../commentary/progress.md), [source](../commentary/source/game.asm), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](r1-commentary-verification.json). All 925 classified and 112 unknown regions covered. No pending readability ranges. Final editorial audit deferred until classification completion.

No formal lead IDs consumed or issued. Redirect should examine [command dispatch, map descriptors, sound and sample boundaries](../commentary/uncertainties.md) alongside the prior bank-tail and gameplay leads. In particular, $8916 selects bank 12 ScanDuelTargets, while $8948 uses bank 13 BuildSprites at the same CPU target. Check the R7 caller before inferring any table. No new gameplay or structural claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect active
Input pass-001b and round 1 commentary, no prior formal leads.

## Round 1 redirect — ready for disassembly

Input and output pass-001b unchanged. ROM classification: 59.76% (156662 / 262160 bytes classified; 105498 bytes unknown). No prior leads. [Leads](leads.json) r1-flow (6835 proposed code) and r1-records (98652 proposed data) ready, r1-orphan blocked (11 isolated RTS bytes with insufficient independent evidence). All unaccepted pending independent review. [Evidence and validation](redirect/r1a/report.md), [exact half-open ledger](redirect/r1a/ledger.json), [candidate physical starts](redirect/r1a/starts.json), [checks](redirect/r1a/results). Use map pass-001b and annotated commentary/source/game.asm. Check switches and standalone contracts before data. [Gameplay](scenarios.json) reached final score, credits and restart artificially. No toolkit issue found.

## Round 2 — disassembly active
Input pass-001b with r1-flow and r1-records for independent review, r1-orphan unresolved.

## Round 2 disassembly — incomplete
ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

The percentage rounds up. 30372 code bytes, 231777 data bytes including header and graphics. All 1404 classified regions have evidence. Header 16 data and CHR banks 0–15 each 8192 image bytes with zero unknown. Observed column counts only instruction bytes marked from accepted trace roots. Reachability of static code and natural use of artificial samples remain open.

PRG | code | data | classified | unknown | observed
---|---:|---:|---:|---:|---:
0 | 0 | 8192 | 8192 | 0 | 0
1 | 0 | 8192 | 8192 | 0 | 0
2 | 701 | 7491 | 8192 | 0 | 245
3 | 0 | 8192 | 8192 | 0 | 0
4 | 334 | 7858 | 8192 | 0 | 54
5 | 194 | 7998 | 8192 | 0 | 0
6 | 2311 | 5881 | 8192 | 0 | 110
7 | 0 | 8192 | 8192 | 0 | 0
8 | 0 | 8192 | 8192 | 0 | 0
9 | 3367 | 4825 | 8192 | 0 | 2089
10 | 0 | 8192 | 8192 | 0 | 0
11 | 3325 | 4864 | 8189 | 3 | 1583
12 | 4520 | 3669 | 8189 | 3 | 1606
13 | 1304 | 6887 | 8191 | 1 | 796
14 | 6993 | 1198 | 8191 | 1 | 2649
15 | 7323 | 866 | 8189 | 3 | 2443

[Leads](leads.json), [input study](redirect/r1a/report.md), [ledger](redirect/r1a/ledger.json), [independent checks and annotations](r2.py), [results](r2checks), [counts](r2record.py). pass-001b retained. Internal map.validate OK. [pass-002 map](../maps/pass-002.json), [generated assembly](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

* r1-flow verified 6835. All seven split dispatch sets land on physical instruction starts, branches and direct edges close without overlap or inline spill. Switched calls resolve via immediate EAE7 sequences, with 14/R7/11/15 post-reset. Handler return patterns include animation jumps to 8204 for the stacked length, command carry returns, IRQ 97DC jump to E724 and display interrupts restoring the bank before common exit. Standalone helper contracts and exact endpoints as in r1a except 875C. X starts at C3, DEX leaves N set, BPL exits after only the store at 06CD. E980 compares X to FF after decrement. Preserve these details for commentary.
* r1-records verified 98652 Static. Checked mixed bank islands by physical instruction occupancy and apparent direct transfers into code. Matches inside sorted spawn triples, compressed pictures, repeated matrices and masked fields lack coherent paths. B472 and B524 apparent calls even straddle a known instruction. All 28 spawn bases, 20-byte map descriptors and non-null picture directories checked, frames contiguous and each expands to 212 bytes. Reused r1a screen, sample and sound tests. Bank 7 BDBB final two words both point to BE14 screen boundary, no claim of valid script selection. Specific directories, address components, text, compressed images, sample extents and indexed fields split out. Generic regions retain patterned planes, run packets and unresolved groupings after indexed operand and layout review. CE6C value 06 follows the permutation of 0 through 5 exactly before eight bit masks, a data continuation with no supported index use.
* r1-orphan remains blocked. [Half-open file offsets](r2gaps.json). CPU singletons 11:C461 CA73 D801, 12:A16F B73A B7DA, 13:A085, 14:8A42, 15:E32B E4CB E50B. No direct entries or absolute operand matches in accepted starts. CA73 follows a closed self-loop and A16F an indirect jump. B7DA follows four entire 31-byte blank packets, E32B follows 28 stage limits. Other bytes follow RTS including the third in a run at 8A42. The repeating boundary pattern suggests deliberate returns but does not separate extra stubs from non-executed separator bytes by itself. Reopen with independent dispatch or routine-template evidence, including comparison with reachable paired exits. No unsupported PC injection. Commentary should check computed references and aliases before redirect.
* [Scenarios](scenarios.json) reused from dock and warehouse combat, alternative poster, boss, dialogue and patched credits through restart. Both r1a ending root sets independently checked against physical starts. 325 more bytes marked Observed only for artificial ending routes. No new runtime replay. No distinct gameplay target suggested by residuals, and ordinary play had reached diminishing gains. Secret remains unconfirmed. Full current-source commentary pending.

## Round 2 — commentary active
Input pass-002, prior reviewed commentary pass-001b. Preserve prior tree and reconcile changes.

## Round 2 — commentary complete

Pass-002 checked across 1,415 regions and 938 reviewed units, including 541 routines and major blocks. Prior tree preserved under round-1. [Byte-identical](r2-commentary-verification.json), [reading copy](../commentary/reading-after.asm), [scope](../commentary/progress.md). No pending source. Corrected the panel tail store, inclusive blank delay and overlapping bank aliases. Screen decoding verified for all fifteen immediate calls, including ten additional streams within existing generic data. Closing screen uses escape coding. Map subdivisions, script choices and character roles remain partly uncertain.

Redirect r1-orphan [eleven isolated returns](r2gaps.json). [Alias findings and comparison leads](../commentary/uncertainties.md), [computed checks](c2stats). No confirmed consumer in the applicable views. Compare adjacent dispatched stubs at bank six mission updates 4/5 and bank twelve hit types 36/37 plus ReturnFromDuelHook. Address the repeated boundary pattern independently of reachability. No map changes or final audit.

## Round 2 — redirect active
Input pass-002, current reviewed commentary and r1-orphan.

## Round 2 redirect r2a — incomplete

Input pass-002. [Review and replay](redirect/r2a/report.md), [control comparisons](redirect/r2a/results), [eleven unknowns](r2gaps.json), [leads](leads.json). Zero proposed or accepted. All eight confirmed adjacent returns have separate control roles. No matching implicit slots, continuation or table overlap distinguishes the eleven spare returns from separators. Full byte-index test yields only a false bank alias. RTS address words do not supply a stack contract. No actionable lead left. Alternate ending portrait confirmed by timed chord, frame, RAM and artificial handler fetch. No map change. Coordinator review required before terminal incomplete decision.

## Coordinator rejection review and final acceptance

I accept the [r2a reasoning](redirect/r2a/report.md) for pass-002. I checked the [comparison and vector scan](redirect/r2a/test.py), [results](redirect/r2a/results) and [assembly](../commentary/source/game.asm). MissionExit and HitAction have distinct slots for consecutive returns. The duel hook consumes only the middle return. An out-of-range hit on A085 uses the wrong bank. WaitForever, RunHitHandler and the six already balanced exits need no additional return. The four packet starts and ActiveStage limit array exclude their trailing bytes from those structures without establishing a non-code role. A spare return and literal separator fit each remaining boundary equally well. This judgment requires neither natural use nor a caller in general. There is no independent handler contract, table extension or discriminating test left on current evidence. No new cycle. Final editorial acceptance active with the eleven bytes explicitly unknown.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

The displayed percentage rounds up. The [store](state.json) has 30,372 code bytes including 11,575 marked Observed across controller and artificial scenarios, and 231,777 data bytes. Both the store and [current map](../maps/current.json) validate. The latter matches [pass-002](../maps/pass-002.json). [Checkpoint rebuild](pass-002-verification.json) and [final editorial audit](../commentary/audit.json) match the input byte for byte. [Editorial review](../commentary/editorial-audit.md) covers 1,415 regions and 940 distinct units in 1,627 records. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md) and [scenarios](scenarios.json) reflect the ending test and separate control replay.

[Leads](leads.json) r1-flow and r1-records were verified in pass-002. The [rejection review](redirect/r2a/report.md) closes this investigation with r1-orphan unresolved. Each physical file offset below names one byte, including the iNES header in the offset calculation. CPU addresses are hexadecimal, in corresponding order. The post-reset view is [14,R7,11,15] with R7 selecting bank 12 or 13 for the switched entries.

PRG bank | File offsets in decimal | CPU addresses
---|---|---
11 | 91249, 92803, 96273 | C461, CA73, D801
12 | 98687, 104266, 104426 | A16F, B73A, B7DA
13 | 106645 | A085
14 | 117330 | 8A42
15 | 123707, 124123, 124187 | E32B, E4CB, E50B

No actionable next test remains. Reopen the affected bytes if an independent entry convention, a bank-correct consumer or other discriminating evidence emerges. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) retain both redirect reports, the first research plan and prior commentary conclusions. Only superseded instruction copies are marked for omission. No archive or publication performed.
