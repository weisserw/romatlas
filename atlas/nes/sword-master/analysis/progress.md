# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Initialized workspace, no prior checkpoint or leads. Baseline pending.

### Pass 001 in progress
Verified [baseline](baseline-verification.json). Sword Master US. Reached forest naturally and final castle artificially. [Routes](scenarios.json), [research](gameplay.md), [execution counts](combat-contexts.json), [stage 7](stage6-contexts.json). Applying static candidates after crosschecking observed contexts.

## Pass 001 results

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

|Physical unit|Code|Other classified|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|4677|3514|1|2095|
|PRG 1|0|8192|0|0|
|PRG 2|0|8192|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|2130|6061|1|1965|
|PRG 5|3630|4561|1|0|
|PRG 6|5376|2813|3|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|0|8192|0|0|
|PRG 12|1|8190|1|1|
|PRG 13|7680|509|3|613|
|PRG 14|5948|2237|7|929|
|PRG 15|7890|300|2|3532|
|CHR 0–15 each|0|8192|0|0|
|Total|37332|224809|19|9135|

4390 distinct physical instruction starts in [scenarios](scenarios.json), 9,135 bytes observed including artificial scenarios. Static code 28,197 bytes. All 585 regions have structural evidence, 74 have labels. Editorial review pending. No incoming leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. Internal validation and portable map validation passed. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [flow](pass1-flow.json). Incomplete. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

See [investigation and exact remaining offsets](investigation.md#remaining-claims-for-redirect). No incoming lead IDs. Natural route from reset through forest combat accounted for 6,995 observed bytes, followed by 2,140 additional observed bytes from stage, encounter and ending shortcuts. [Scenario checklist](scenarios.json) links per-route evidence and gains. Next phase should review the entire verified listing including the duplicated historical code and the seven stage routes. Keep static contracts distinct from reachability.

## Round 1 · commentary active
Input pass-001, verified identical. No lead IDs consumed or produced. Review all classified source and explain unknowns. See [structural handoff](investigation.md).

### Round 1 commentary outcome

Verified pass-001 input to [commentary source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [review](../commentary/review.json). All currently classified source covered and 19 unknown bytes explained. [Fresh rebuild](../commentary/pass-001-verification.json) byte-identical. [Handoff with examples](../commentary/progress.md#round-1-pass-001-handoff) and [redirect questions](../commentary/uncertainties.md). No lead IDs consumed or produced. Structural classification unchanged at 99.99% (262141 / 262160). Final editorial audit pending.

Round 1 commentary follow-up corrected debug latch and CHR selector aliases and explained input priority, wrapping and release logic. [Updated review locations and examples](../commentary/progress.md#round-1-follow-up), fresh byte-identical verification and reading refresh. No structural changes or lead IDs.

### Round 1 · redirect active
Input pass-001 and repaired commentary. Verified reading samples MoveByHeading, DecodeEvent, RunReadyTasks, sprite reflection and debug page selection. Latch reuse and wrapped tile selection clarified on return to commentary. No incoming IDs. Investigate the 16 residual intervals.

### Round 1 redirect handoff

Pass-001 and commentary follow-up. [R1-01 through R1-06 ready and R1-07 blocked](leads.json). [Review](redirect/r1-tails/review.md) and [exact complement](redirect/r1-tails/comparison.txt). Independently aligned routines, return groups, NOP exits and truncated operand copies support 15 static instruction and three generic data bytes for review. No changes accepted yet. Still 262141 / 262160 classified and 19 unknown in 16 intervals. D02E has no matching module boundary or bank-six entry. Further gameplay does not discriminate these historical and transfer-tail roles. No toolkit issues. Source and verification unchanged. Next phase is independent disassembly review.

## Round 2 · disassembly active
Input pass-001. Review R1-01 through R1-06 on individual merits, carry R1-07. Existing progression coverage through credits.

## Pass 002 results

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

|Physical unit|Code|Other classified|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|4678|3514|0|2095|
|PRG 1|0|8192|0|0|
|PRG 2|0|8192|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|2131|6061|0|1965|
|PRG 5|3631|4561|0|0|
|PRG 6|5376|2815|1|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|0|8192|0|0|
|PRG 12|2|8190|0|1|
|PRG 13|7683|509|0|613|
|PRG 14|5954|2238|0|929|
|PRG 15|7892|300|0|3532|
|CHR 0–15 each|0|8192|0|0|
|Total|37347|224812|1|9135|

Incomplete. The percentage rounds up. R1-01 through R1-06 verified with 15 static code and three static data bytes, bringing static code to 28,212 bytes. R1-07 remains blocked at physical $D02E in PRG 6, CPU $B01E with [null,6,14,15]. [Lead outcomes](leads.json), [review](investigation.md#pass-002-evidence), [annotations](class2.py). No change in fetch coverage or reachability. Reused [seven-stage progression through credits](scenarios.json), including artificial encounters and ending. Remaining gameplay alternatives cannot distinguish a panel exit from an overlay remnant.

All 585 prior regions preserved, 601 total. Internal validation and export passed. [Checkpoint map](../maps/pass-002.json) matches the internal store. [Generated assembly](../generated/pass-002/game.asm) validated and [rebuilt byte-identically](pass-002-verification.json). Commentary should update the former gaps, preserve the actual default target at $996C and keep the one raw byte separate from the operand at $D02F. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active
Input verified pass-002, R1-01 through R1-06 accepted. Carry R1-07. Preserve round 1 and recheck changed regions.

[Commentary handoff](../commentary/progress.md) covers all 602 intervals and 1526 units. Verified [rebuild](../commentary/verification.json) and inspected ResolvePose record decoding and reflection, DispatchObject, note format selection and panel boundary. Prior work preserved in round-1. No lead changes.

### Round 2 · redirect active
Pass-002 with R1-07 remaining. Review the final byte against own and adjacent panel roles.

### Round 2 redirect outcome

Verified pass-002 unchanged. [Review and exact residual](redirect/r2-panel/review.md) and [history](leads.json). R1-07 still blocked at PRG 6 physical $D02E CPU $B01E with [null,6,14,15]. Additional layer, boundary and alias tests did not distinguish a return from residual data. No proposals or acceptances. 262159 / 262160 classified. Incomplete, pending coordinator review. [Artificial Game Over shortcut](scenarios.json) adds 161 instruction starts and 327 fetched bytes, all in bank 15. Combined 4551 distinct starts and 9462 bytes including artificial scenarios. Map provenance remains 9135 Observed bytes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Coordinator rejection review and final acceptance

I checked the [rejection review](redirect/r2-panel/review.md), [bank windows, word hits and transitions](redirect/r2-panel/results.txt), the physical bytes and the relevant panel and split routines. The final two FF bytes at D02C–D02D match the end of the earlier comparison panel at CDC0. The setup has returned at CFFF. No text field or template extends to D02E. Bank 13 has A9 at 1B02E and its exact FE1-byte match starts at D02F. That difference narrows the overlay boundary without indicating code versus data. The RTS after configuration at 1ECD1 is targeted from the following split routine by F0 FB, unlike the detached byte before the partial operand. A matching passive exit template supported the accepted returns, whereas here the only match is opcode value. No entry is required for static classification, but the literal hits straddle other instructions and supply no additional evidence. The Game Over path adds only fixed-bank fetches. There is no remaining discriminating test supported by these observations. R1-07 remains unknown. Accepted terminal incomplete for structural research. Final editorial acceptance in progress.

## Terminal handoff · round 2 · incomplete ROM

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

The rounded percentage includes 37,347 code bytes and 224,812 non-code bytes. Physical $D02E in PRG 6 is the sole gap. R1-01 through R1-06 verified. R1-07 has no supported next test after the [rejection review](redirect/r2-panel/review.md) and coordinator check above. Reopen on an independently supported panel counterpart, layer boundary with a demonstrable role or banked consumer. [Lead history](leads.json) and [investigation](investigation.md) preserve the decisions. [Scenario coverage](scenarios.json) includes RAM shortcuts and totals 9,462 fetched bytes. The last 327 were already classified statically in pass-002.

[Pass-002](pass-002-verification.json) and [final commentary](../commentary/verification.json) rebuilt byte-identically. The configured release binary validated the store and current map again. Both match the checkpoint and frozen commentary inputs. Confirmed final hashes against [audit](../commentary/audit.json), 602 reviewed intervals and 1,534 unit records. The [editorial handoff](../commentary/progress.md#final-editorial-acceptance) records corrected return ownership and Game Over behavior. [Reading copy](../commentary/reading-after.asm) and [uncertainties](../commentary/uncertainties.md) are current. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both redirect plans and reviews and the previous commentary handoff and uncertainties. Only three duplicate instruction files are marked for omission. All nine additional Markdown paths accounted for. No archive, cleanup or publication performed. Final disk check showed 19 GiB free and 140 MiB scratch.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's one-byte exception. Verified the ROM SHA-256 against workspace.json before and after the pass. The saved state, current map and pass-002 independently gave the exact physical complement `[[53294,1]]`. The sole addition via map.annotate is region 602, Manual generic Data, confidence 0.5, physical [$D02E,$D02F), PRG 6, CPU $B01E with [null,6,14,15]. Meaning unknown. [R1-07](redirect/r2-panel/review.md) remains ambiguous between a detached RTS and overlay residue. The user authorized classification without structural proof for this byte only. Keep it separate from the $D02F operand. No execution claim.

All 601 earlier annotations preserved. All 602 regions have evidence notes. The [pass-002 table](#pass-002-results) still applies except PRG 6 now has 5,376 code, 2,816 other classified and zero unknown. Totals are 37,347 code and 224,813 other classified. All banks fully covered. No new gameplay or redirect work. [Scenario fetches](scenarios.json) remain 9,462 bytes including artificial runs, with 9,135 bytes mapped Observed.

Internal and exported map validation passed. Saved state, [current map](../maps/current.json) and [pass-003 map](../maps/pass-003.json) are byte-identical. [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary pending.

## Round 3 · commentary handoff

[Pass-003 readability](../commentary/progress.md) complete across 602 intervals and 1,534 units. [Round 2](round-2/commentary/) preserved before preparation. Manual Data at physical $D02E remains [unresolved in meaning](../commentary/uncertainties.md). Checked pose timing, pickup branches, relative spawns, scene fields and panel boundary. [Verified byte-identical](../commentary/pass-003-verification.json), refreshed [reading copy](../commentary/reading-after.asm). No deferred ranges. Final editorial acceptance pending.

## Round 3 · redirect closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified [pass-003](../maps/pass-003.json) has no gaps or overlaps and retains all 601 previous regions unchanged. The [reading copy](../commentary/reading-after.asm#L8836) keeps the sole Manual Data exception at physical $D02E separate from the panel text and the $D02F operand. [R1-01 through R1-06](leads.json) remain verified. R1-07 remains blocked on structural meaning only. The [round 2 review](redirect/r2-panel/review.md) still applies. No new consumer, boundary evidence or execution claim contradicts it. No ready leads or further classification round. Final editorial acceptance pending. Free space 19 GiB, scratch 140 MiB.

## Terminal handoff · round 3 · complete under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262,159 bytes. The sole fallback is physical [53294,53295), offset $D02E in PRG 6. The user authorized Manual generic Data for this one byte without structural proof. The $60 could be a detached RTS or overlay residue. [R1-07](redirect/r2-panel/review.md) remains unresolved. No new reachability or gameplay claim. [Lead history](leads.json) unchanged.

Validated the internal store and [portable map](../maps/current.json). Both match the [pass-003 checkpoint](../maps/pass-003.json) and frozen commentary inputs. The [checkpoint](pass-003-verification.json) and [final source](../commentary/verification.json) rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed across 602 regions and 1,534 units. See the [editorial checks](../commentary/progress.md#final-editorial-acceptance), [reading copy](../commentary/reading-after.asm) and [uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) preserve the game profile, fallback record, both redirect plans and reviews, and both earlier commentary handoffs and uncertainty records. Six duplicate instruction files are marked for omission. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) records no toolkit issues found. Free space 19 GiB, scratch 140 MiB.
