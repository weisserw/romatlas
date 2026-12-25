# Disassembly progress

At initialization, workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no baseline or consumed leads. Separate worker disasm1 owns this phase.

## Pass 001 · incomplete · disassembly handoff

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

Rounding hides two unresolved physical intervals, $0B59–0B5A and $0DD2–0DD3 inclusive. Code 25,916 bytes. Data including padding and header 105,168. All 685 regions carry evidence, commentary pending. No initial leads. See [investigation and static evidence](investigation.md), [scenarios and RAM patches](scenarios.json) and [gameplay](gameplay.md). Natural solo title, street and house, artificial forest, school, Freddy battle and ending. [Sampled opcode starts](hits1.json) comprise 2,685 natural and 3,004 artificial, union 3,283 starts covering 7,332 instruction bytes. Untraced spans do not count.

|PRG 8 KiB|Code|Data|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|0|5465|2723|4|2473|
|1|5159|3033|0|1279|
|2|5957|2235|0|1027|
|3|4323|3869|0|683|
|4|2272|5920|0|762|
|5|0|8192|0|0|
|6|0|8192|0|0|
|7|49|8143|0|11|
|8|1829|6363|0|873|
|9|0|8192|0|0|
|10|0|8192|0|0|
|11|295|7897|0|19|
|12|447|7745|0|194|
|13|0|8192|0|0|
|14|0|8192|0|0|
|15|120|8072|0|11|

[Baseline](baseline-verification.json) verified. map.validate OK, [state](state.json) saved and [current map](../maps/current.json) exported. [pass-001 map](../maps/pass-001.json) SHA256 f71326f002a77b986adb62623bd8247a177861e14b86c80feb686c108df89e93. [Generated source](../generated/pass-001/game.asm) [verified byte-identical](pass-001-verification.json) SHA256 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0. [Toolkit issues](toolkit-issues.md) records one confirmed input protocol mismatch NES-01, worked around, no blockers. Next phase is source commentary then redirect review of remaining pairs.

## Round 1 — commentary active

Input pass-001, verified current map. Disassembly produced no formal lead IDs. Review all classified source and document both residual pairs. Next handoff goes to redirect.

## Round 1 commentary handoff

[Source review](../commentary/progress.md) complete for pass-001. All 687 entries reviewed, [byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No map edits. Redirect should check [C1 and the two gaps](../commentary/uncertainties.md), especially the forced branch above GroundInputWords. NES-01 remains the sole confirmed [toolkit issue](toolkit-issues.md), worked around. No blockers. Editorial audit pending.

## Round 1 — redirect active

Input pass-001, complete commentary. Investigate C1 and both residuals together.

## Round 1 redirect handoff

[Pass-001 review](redirect/r1/report.md) produced [three ready leads](leads.json). C1 corrects eight existing bytes. R1-title and R1-dream propose Static generic data for $0B59–5A and $0DD2–D3. Still 131084 classified and 4 unknown pending independent disassembly review. No new scenario, toolkit issue or blocker. NES-01 workaround retained.

## Round 2 — disassembly active

Input pass-001 and redirect-001. Review C1, R1-title and R1-dream independently.

## Pass 002 · structural classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

25,908 code and 105,180 data including header and padding. All 688 regions carry evidence. [Independent review](investigation.md) verified [C1, R1-title and R1-dream](leads.json). Region 258 shortened by eight bytes for GroundInputWords (686). Isolated pairs 687 and 688 classified Static generic Data, exact uses unknown. [Scenarios](scenarios.json) and [sampled coverage](hits1.json) reused unchanged, 3,283 opcode starts covering 7,332 bytes. No new execution or reachability claims.

|PRG 8 KiB|Code|Data|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|0|5465|2727|0|2473|
|1|5151|3041|0|1279|
|2|5957|2235|0|1027|
|3|4323|3869|0|683|
|4|2272|5920|0|762|
|5|0|8192|0|0|
|6|0|8192|0|0|
|7|49|8143|0|11|
|8|1829|6363|0|873|
|9|0|8192|0|0|
|10|0|8192|0|0|
|11|295|7897|0|19|
|12|447|7745|0|194|
|13|0|8192|0|0|
|14|0|8192|0|0|
|15|120|8072|0|11|

map.validate passed. [State](state.json) and [current map](../maps/current.json) saved. [Pass-002](../maps/pass-002.json) SHA256 c7c4f2d747e0336fbd241341932d451a6fcbc6247e93941d612f6e267f64187e. [Generated assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) SHA256 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0. [Toolkit issues](toolkit-issues.md) NES-01 workaround unchanged, no new findings. Full current commentary and editorial review pending. Update the three old uncertainty notes and check all changed region boundaries.

## Round 2 — commentary active

Input verified pass-002, all three redirect-001 proposals accepted. Carry forward from pass-001 by physical range.

## Round 2 commentary handoff

[Pass-002 commentary](../commentary/progress.md) complete. All 688 entries reviewed. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Prior commentary](round-1/commentary/progress.md) preserved. C1 now uses named handler words. Both isolated pairs remain generic data with unknown uses. No new structural leads, issues or blockers. Editorial audit pending after redirect.

## Round 2 — redirect active

Input pass-002 with all 688 entries reviewed. Reconcile C1 and both pairs against updated evidence, zero remaining gaps.

## Round 2 redirect handoff

Pass-002 zero residuals, three previous leads verified. [Resource and separator review](redirect/r2/report.md) traced two descriptor streams into uniform FF runs. R2-buffer and R2-ending ready for disassembly, 48 bytes proposed Padding to Data, none accepted here. No new runtime or toolkit findings.

## Round 3 — disassembly active

Input pass-002 and redirect-002. Check literal video stream tails against the two Padding annotations.

## Pass 003 · structural classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

690 contiguous evidence-backed regions. 25908 code and 105180 data including header and padding. [Leads](leads.json) R2-buffer and R2-ending verified by [independent transfer counts](pass3.py) after matching [redirect results](redirect/r2/results.txt). 48 bytes Padding to Static Data. No change to reachability. Reused [scenarios](scenarios.json) through school, encounter and artificial ending. No unresolved gameplay question affects classification.

|Physical bank|Code|Data incl. padding|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|5465|2727|0|
|1|5151|3041|0|
|2|5957|2235|0|
|3|4323|3869|0|
|4|2272|5920|0|
|5|0|8192|0|
|6|0|8192|0|
|7|49|8143|0|
|8|1829|6363|0|
|9|0|8192|0|
|10|0|8192|0|
|11|295|7897|0|
|12|447|7745|0|
|13|0|8192|0|
|14|0|8192|0|
|15|120|8072|0|

map.validate passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) saved. [Verification](pass-003-verification.json) byte-identical to input 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0. [Toolkit issues](toolkit-issues.md) NES-01 confirmed controller protocol mismatch, buttons array workaround, no blocker or new finding. Commentary should review the two splits and adjacent resource descriptions before editorial audit.

See [investigation](investigation.md) for exact counts and assumptions.

## Round 3 — commentary active

Input verified pass-003, R2-buffer and R2-ending accepted. Preserve pass-002 before preparing.

Round 3 [commentary](../commentary/progress.md) complete on pass-003. Both video tails and shortened separators reviewed with decoder and scroll dependencies. All 690 entries and 1,015 units reviewed. Byte-identical verification passed and reading copy refreshed. No open structural lead from commentary. NES-01 remains the only [toolkit finding](toolkit-issues.md), a confirmed protocol mismatch with a working buttons array workaround. No blocker. Redirect next, editorial audit pending.

## Round 3 — redirect active

Input pass-003 with all 690 entries reviewed. Verify resolution of the two video tails and assess any new leads.

Round 3 [redirect](redirect/r3/report.md) complete on pass-003. Both accepted literal tails agree with service and caller paths. Independent scroll decode found overlapping reads within GraphicsPayload only. No ready leads, zero proposed and zero accepted in redirect, 0 unknown of 131088. Previous gameplay milestones retained. No new toolkit issue. Editorial audit and final verification pending.

## Round 3 — final editorial acceptance active

Pass-003, no open leads. Check redirect-003 scroll overlap notes and final readability, run audit.

## Round 3 final handoff — pass-003 accepted

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The exact physical partition has 25,908 code bytes, 103,699 data bytes including the header and 1,481 padding bytes. All 690 regions have evidence. The coordinator checked abutting offsets and AxROM execution views, and the configured binary validated both the [store](state.json) and [portable map](../maps/current.json). Both match [pass-003](../maps/pass-003.json) and the frozen commentary inputs. [Checkpoint rebuild](pass-003-verification.json) and [editorial rebuild](../commentary/verification.json) match the original SHA256 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0.

[Final editorial review](../commentary/editorial-audit.md) resolved audio descriptions and overlapping scroll reads. [Audit](../commentary/audit.json) passed for all 690 regions and 1,015 unit records. Verified source hashes, code review coverage and exact expansion of the [reading copy](../commentary/reading-after.asm). No deferred ranges.

All five [leads](leads.json) verified. [Round 1](redirect/r1/report.md) identified C1 and the two isolated pairs. [Round 2](redirect/r2/report.md) identified two literal video tails. [Round 3](redirect/r3/report.md) confirmed the boundaries and produced no new leads. [Interpretation limits](../commentary/uncertainties.md) include the purposes of the skipped pairs and some actor and sound fields. Sampled execution covers 7,332 instruction bytes including artificial scenarios. [Routes](scenarios.json) distinguish normal play from controlled visits to later areas, Freddy and the ending. No natural completion or full compatibility claim. [NES-01](toolkit-issues.md) is a confirmed input protocol mismatch with a working buttons array workaround. No blocker.

[Archive options](../archive-options.json) preserve all three redirect plans and reports plus earlier commentary handoffs and uncertainties. Only six duplicate instruction files from saved rounds are designated for omission. All 26 Markdown paths accounted for under the selection contract. No archive, cleanup or publication performed. Historical script and trace links refer to local evidence. Free space at acceptance was 22 GiB with 12 KiB in analysis/scratch.
