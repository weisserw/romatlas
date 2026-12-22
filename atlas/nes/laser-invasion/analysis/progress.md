# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized state, no baseline or incoming leads. Verification pending.

## Round 1 disassembly • incomplete • pass-001b

ROM classification: 99.90% (261907 / 262160 bytes classified; 253 bytes unknown).

|Area|Code|Data incl. header, CHR and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7085|1014|8099|93|
|PRG 1|5655|2537|8192|0|
|PRG 2|7102|1068|8170|22|
|PRG 3|6123|2049|8172|20|
|PRG 4|0|8192|8192|0|
|PRG 5|1107|7085|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|1338|6852|8190|2|
|PRG 9|0|8192|8192|0|
|PRG 10|3364|4775|8139|53|
|PRG 11|3655|4518|8173|19|
|PRG 12|0|8192|8192|0|
|PRG 13|4711|3469|8180|12|
|PRG 14|5765|2401|8166|26|
|PRG 15|6762|1424|8186|6|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|
|Whole ROM|52667|209240|261907|253|

 1672 regions, 1672 evidence annotations, 46 labels. 44 gaps.
3974 distinct physical instruction starts
5204 distinct physical instruction starts

Counts from nonoverlapping internal roles. Controller-only then combined observed starts above. Combined observed spans 11119 bytes. The remaining code is static. No editorial review yet. No incoming lead IDs. no toolkit issues found [report](toolkit-issues.md).

Baseline verified once. Initialized empty state loaded. Internal map.validate, map.export and map.save succeeded in both batches. [Intermediate pass-001](pass-001-verification.json) 259283 classified, 2877 unknown, then [final pass-001b](pass-001b-verification.json) following residual review in the same pass. Both verified byte-identical with input SHA256 98a180a3c7b99bf05d3ad991e1ca458f56af79c332b7f65e28478dcbc86f6680. Current [checkpoint](../maps/pass-001b.json) SHA256 c0a0fa78c5e770dc1f2e7107ca92df178c80f0d0ac8e5613862b16b8ca181ed1, [generated assembly](../generated/pass-001b/game.asm), diagnostics empty.

[Scenarios](scenarios.json) give frame counts, patches, sampled starts, route-specific captures and replay scripts in analysis/r1. See [gameplay](gameplay.md). Natural title through takeoff, banking, attack and aircraft. Artificial briefing selectors, maze, gallery, fortress attack and explosion escape, congratulations score. No claim of natural late progression or credits. Detail capacity zero, aggregate drops zero on completed traces. Partial loops cut during selectors 4 and equipment 5, no coverage relied on from those iterations. Practical progression and repeated samples now mostly return known code. No understood need for register injection. Snapshots local. The duplicate natural snapshot path failed after trace save, original flight.snap preserved. Replay script now writes a distinct name.

[Scanner](r1/scan.py), [closure](r1/close.py), [annotations](r1/build.py), [gap followup](r1/finalize.py) record evidence, not resume commands. Power-on [15,15,15,15] RAM0 at $6000 and no high PRG RAM. Reset $E001 maps 1E011, NMI $E072 and IRQ $F010 fixed in page 15. Static discovery RPC from reset (limit 1, default 1000 budget, use_observed false) returned 12 candidates and seven references with no diagnostics. Continued with bounded local official-opcode closure over physical backing and contextual fetch roots, verifying branches, rejecting conflicts and using the fixed pair [14,15] after setup. Mapper writes and transient contexts matter. $E9C8 saves and replaces low page, $EA09 second, $EA4A pair. $E9EA/$EA2B/$EA74 unwind. Tags $90+page at slot bases cross-check restoration. Normal low pair [0,1], [2,3] via $D8DC into $CF51, [10,1] for briefing and $AE2E, [10,5] finale, [8,3] maze, [13,3] gallery, [11,12] audio. Static views are representative entry contracts for the mapped instruction bytes, not complete per-cycle bank trajectories. Recheck nonexecuting slots at accessor/wrapper boundaries before interpreting references. Contextual roots in *.json.gz retain sampled views.

$E7EE doubles A and pops stacked return to index inline words then jumps via $02. Audio $8EE2 in page 11 does likewise via $EB. Treat as barriers and check targets against adjacent handler starts, same-selector tables and code ownership. 134 inline spans checked with analysis.pointers, independently supported by dispatch and aligned handlers. Example $75CC physical has 34 entries to the first body including late gallery handlers in [13,3]. $855A in briefing consumes inline data addresses instead. No claim every selector is used. Physical $1BEEB cycle bounded by CMP #7, corresponding message IDs and common selector writes establish a separate start-mode routine despite uncertain caller. Additional isolated contracts in finalize.py include paired bank wrappers and A/Y countdown helpers.

Non-code evidence includes declared CHR, ASCII footer, screen, palette, audio and object runs. Checked candidate references, adjacent consumers, repeated records, no conflicting accepted flow. Apparent calls in data at $8E37, $14960, $1728D and $1F20E fit palette, tile updates, audio and numeric records respectively. Generic data does not imply exact formats. First sweep [gaps](r1/first-gaps.txt) narrowed by inspecting runs including $35A7–3AAE and standalone flow. [Final residual](r1/unknown.txt) uses physical hex half-open intervals.

Next commentary should review full current source, especially static bank assumptions, small constants and handler names. Redirect should distinguish patterned $887–8D6 from actual entry via bank 0 $8877. Transfers at physical $6E9/$6EC, selector words and wrapper $1C368 conflict with apparent four-byte tuples and unofficial opcode at target. Resolve intended role via indexed consumers and selector conditions. Check standalone $778E in [13,3] against branch destination and countdown siblings, $15482 in [10,1] against existing $948F/$94CC instruction boundaries, and $149A7 pointer prefix against nearby briefing reads. Tiny RTS, INY and constant islands require discriminating structure, beyond straightforward closure. No terminal exhaustion assessment.

## Round 1 · commentary active

Disassembly closed at pass-001b, no lead IDs consumed or produced. [Handoff](r1/handoff.md). Commentary input pass-001b. Verification pending.

## Round 1 commentary • pass-001b

[Handoff](r1/commentary.md). Full current-source review, 1,716 entries and 2,843 unit records. Byte-identical [verify](../commentary/verification.json) passed and reading copy refreshed. No classification changes, 253 bytes still unknown. No incoming leads. C1–C3 are [commentary questions](../commentary/uncertainties.md) for redirect. No toolkit issues found.

Round 1 commentary revision on unchanged pass-001b. [Revised handoff](r1/commentary.md) documents loop review and routine corrections, review inventory, fresh byte-identical verification and refreshed reading copy. C1–C3 unchanged.

## Round 1 · redirect active

Input pass-001b with [revised full commentary](r1/commentary.md), verified after mechanism and loop corrections. Investigate C1–C3 and residuals.

## Round 1 redirect • pass-001b

[Attempt 001](redirect/001/handoff.md) investigated C1–C3, compared all residuals to indexed readers, stack and sibling paths, detected a gallery misclassification and visited credits and hidden controls artificially. [15 ready leads](leads.json) propose 253 unknown bytes plus a three-byte correction. Zero accepted here. Incomplete pending independent review. [Report](toolkit-issues.md) • no toolkit issues found.

## Round 2 · disassembly active

Input pass-001b, redirect 001 produced the following pending leads for independent review. R1-gallery, R1-timer, R1-steer, R1-wrapper, R1-area, R1-brief, R1-rate, R1-queue, R1-sound, R1-pitchmisc, R1-encounter, R1-visual, R1-audio, R1-skip, R1-returns

## Round 2 disassembly • pass-002b • structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

|Area|Code|Data incl. header, CHR and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7091|1101|8192|0|
|PRG 1|5655|2537|8192|0|
|PRG 2|7102|1090|8192|0|
|PRG 3|6141|2051|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|1107|7085|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|1338|6854|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|3394|4798|8192|0|
|PRG 11|3666|4526|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|4714|3478|8192|0|
|PRG 14|5787|2405|8192|0|
|PRG 15|6762|1430|8192|0|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|
|Whole ROM|52757|209403|262160|0|

 1720 regions, 1720 evidence annotations, 67 labels. 0 gaps.
3974 distinct physical instruction starts
5204 distinct physical instruction starts

Observed counts above use retained controller-only then combined R1 samples. Observed map spans 11,119 bytes. No new runtime claim. Reused [scenarios](scenarios.json) through artificial credits and hidden controls, [gameplay](gameplay.md) updated. No productive replay or PC edit for distinguishing isolated structural roles.

Loaded pass-001b. [Checks](r2/check.txt), [return comparison](r2/cohort.txt), [handoff](r2/handoff.md) and [lead history](leads.json). Verified all 15 statically, no unchanged retries recommended. Effective slots as recorded per range, RAM0 at $6000, no high RAM slots. All edits Static, 253 unknown bytes resolved plus two corrections. Internal validation, export, save and checkpoint succeeded. [First verify](pass-002-verification.json) then corrected $4955 comparison and animation annotation, [final verify](pass-002b-verification.json) byte identical SHA256 98a180a3c7b99bf05d3ad991e1ca458f56af79c332b7f65e28478dcbc86f6680. [Checkpoint](../maps/pass-002b.json) SHA256 097c663e134fa93c85945fa14ae35da1090971c139b4f8037a0abae6c47fe519 matches saved state and current export. [Current assembly](../generated/pass-002b/game.asm) needs new commentary review. [Report](toolkit-issues.md) • no toolkit issues found.

- R1-gallery verified. Three CMP origins and consistent spacing. Carry exhaustive BCS/BCC leaves no fallthrough into $1AA2F. Split region 1052 there, preserve BMI destination $1AA32 and later RTS. No saved fetch conflict.
- R1-timer verified. DEC branches +6 to the JMP. $1AA66 also calls its periodic $86C8 target. Expiry starts animation $22.
- R1-steer verified. $56 initialized to 80, before/after guards and indexed loads at $713/$7C4 fit all 80 limits. Mode 3 mission 4 is possible but Sequence 0..3 fails 7/8 gate, mission 1 dispatch returns. Transfers alone do not outweigh the read contract and incompatible stack behavior.
- R1-wrapper verified. Exact flanking 12-byte bank wrappers and paired save/restore contract. No propagation through $8877.
- R1-area verified. Double Y decrement and $4E comparison match $7673. Both exits checked at physical $774A and $759E.
- R1-brief verified. Mission doubled and two reads plus carry addition recover six stream bases including shared $8BFC. $92FD/FE load $9504 independently.
- R1-rate verified. Compare 8, opposite complements and X=1 agree with the $948F INX direction fork and $94CC exit.
- R1-queue verified. $04 survives primary enqueue and bank restore. BNE joins STA $02 after header setup. Require restored page 4 for second lookup.
- R1-sound verified. Clear $0749 beside analogous $074C path, same $8263 continuation and field checked in noise processing.
- R1-pitchmisc verified. Paired display triples with base read and two spawn centers at $B0 and $50. No six-value domain assertion.
- R1-encounter verified. Confirmed indexed mask, position, threshold and paired split reads. Keep $9700 quartet generic given uncertain latch range.
- R1-visual verified. Confirmed nine bounded groups and queue X=1,2 relative to $FF92. PathStep can wrap at 4 as well as 3. $9A26 group ends at independent $9A29 entry, no blanket index limit.
- R1-audio verified. Two indexed audio limit groups. FF twins after LDX $07CA and RTS cannot form ISC without consuming next routine bytes. Generic data.
- R1-skip verified. First preincrement mirrors $8440 before stream read. Consecutive skips rejoin the shared $8529 command and then $8440 for totals 4,3,2. No earlier selector asserted.
- R1-returns verified. Verified retained return pattern by cohort and local bounds including connected correction at $D50. See handoff for limitations.

## Round 2 · commentary active

Input pass-002b, all 15 leads adjudicated. Reconcile previous commentary and review.

[Commentary handoff](r2/commentary.md) on unchanged pass-002b. Verified equal, refreshed reading, 1720 regions and 2912 units reviewed. Prior C1–C3 addressed. No new leads.

## Round 2 · redirect active

Input pass-002b. Review remaining uncertainties and structural consistency.

## Redirect 002 • pass-002b

[Review](redirect/002/handoff.md) and [artificial bank probe](redirect/002/probe.log). Context test resolves page 3 on the maze probe path. Independent instruction destination audit and retained exit review support no structural change. 262160 classified, zero unknown. Empty lead delta. Final editorial review remains. [Toolkit](toolkit-issues.md) no issues found.

## Final editorial acceptance active · pass-002b

No pending leads. Verify the probe correction, review inventory, source fidelity and archive document selection. See [preserved lead decisions](r2/decisions.md).

## Terminal handoff • round 2 • pass-002b

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and final commentary acceptance complete. The [current map](../maps/current.json), internal state, frozen commentary inputs and [checkpoint](../maps/pass-002b.json) have the same SHA256, 097c663e134fa93c85945fa14ae35da1090971c139b4f8037a0abae6c47fe519. Both map.validate after reload and stock map validation passed. Checked each code view against physical storage, all evidence fields and continuous coverage. [Counts](r2/counts.md) give 52,757 code and 209,403 non-code bytes. The map marks 11,119 bytes Observed including artificial scenarios. Later probes remain separate [scenario evidence](scenarios.json). Coverage does not establish natural execution. [All 15 leads](leads.json) verified, no pending structural change after [redirect 002](redirect/002/handoff.md).

[Final editorial findings](../commentary/editorial-audit.md) incorporate the page-three probe and preserve [uncertainties](../commentary/uncertainties.md), including weaker inferred exits, anomalous pitch transfers and variable bank and index contexts. [Audit](../commentary/audit.json) passed 1,720 regions and 2,914 units. The [checkpoint](pass-002b-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. All 41,757 lines in the [source](../commentary/source/game.asm) match the [reading body](../commentary/reading-after.asm). [Coordinator checks](current-audit.json) cover current hashes, inventory, source references and document accounting. [Archive options](../archive-options.json) preserve the additional conclusions, decisions and handoffs. Only duplicate historical instruction templates are marked for omission. Nothing archived, deleted or published. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
