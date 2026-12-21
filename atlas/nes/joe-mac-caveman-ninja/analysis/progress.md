# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

## Pass 001 disassembly · incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounding only. 37330 code, 224828 data including header, text and image. 747 classified regions with evidence, 67 labels, commentary pending. 4084 observed opcode starts covering 9197 instruction bytes (5592 natural first, 3605 additional artificial). Counts from state.json, physical bytes, including the $DFFF operand in next bank.

|PRG bank|Code|Data|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|0 through 6 each|0|8192|0|0|
|7|3984|4208|0|682|
|8|3728|4464|0|950|
|9|4494|3698|0|549|
|10|2728|5464|0|1173|
|11|2071|6121|0|999|
|12|7200|991|1|68|
|13|1339|6853|0|720|
|14|4162|4029|1|1165|
|15|7624|568|0|2891|
|Header|0|16|0|0|
|CHR 0 through 15 each (8 KiB)|0|8192|0|0|

No incoming leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record routes. Default per segment 30M ticks, 150s timeout (lib.py), trace detail capacity zero by design. An exploratory 180-frame traced attempt timed out at 30s and a longer replay was stopped, neither contributed claims. Use the saved shorter windows. Each d1/*.json trace contains summary (detail discarded, no aggregate drops) and physical opcode, PC, effective bank tuples. Incremental unique opcode gains in graph.py processing order n35 912, s0 1591, end0..4 256/27/350/1/1, s1/2/4/5/7/8/9 676/85/86/0/81/17/1. End captures cumulative. Avoid overwriting captures during replay.

[Baseline](baseline-verification.json) verified. map.validate passed, map.save to state.json, map.export to ../maps/current.json and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Frozen [map](../maps/pass-001.json) SHA256 38837300593248d9471344c8876020582baf779e2d419d79b8cfbc4b8b8368b3. [Source](../generated/pass-001/game.asm). No blockers, [no toolkit issues found](toolkit-issues.md).

Redirect questions at file $199C5 (12:$B9B5) and $1CFCD (14:$CFBD), both $60. The former follows five stage heights indexed by $04B4 >> 1, just before separate setup at $B9B6. Check possible sixth constant vs subroutine return using related bank 12 patterns. The latter separates a DMC-like bitstream and SEI reset entry. Recover sound record $036B/$036C start and length constraints and compare endpoints. No direct JSR/JMP to either byte seen. Isolated RTS ambiguity remains, and no conclusion about liveness follows.

## Round 1 · commentary active

Input pass-001 verified, no lead IDs consumed or produced by disassembly. Coordinator confirmed unique coverage and reported rounded percentage with both gaps.

## Round 1 · commentary handoff

Pass-001 to [commentary](../commentary/progress.md). All 749 spans reviewed, including two boundary notes. [Fresh verification](../commentary/pass-001-verify.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed or produced. No classified source deferred. No toolkit issues found. [Redirect questions](../commentary/uncertainties.md) remain at file $199C5 and $1CFCD. Map and internal state unchanged. Final editorial acceptance pending.

## Round 1 · redirect active

Input pass-001 and verified current commentary. Investigate both isolated bytes and review progression.

## Round 1 · redirect handoff incomplete

Pass-001 unchanged. [Exact complement and rejection review](redirect/r1/review.md), [primary checks](redirect/r1/check.txt), [leads](leads.json). Added R1-height and R1-sample blocked, none ready, zero proposed or accepted. File $199C5 and $1CFCD still unknown, 262158/262160 classified. [Scenarios](scenarios.json) added phases 3/6 and THE END then ranking. Aggregate drops zero, detail capacity zero. New artificial starts 73/0/364 in that order, cumulative 4521 distinct starts covering 10097 instruction bytes, including 5592 natural, in research traces only. Internal evidence and map remain at pass-001. No toolkit issues found ([report](toolkit-issues.md)).

## Round 1 · final commentary acceptance

Input pass-001 plus R1-height and R1-sample rejection findings, no new lead IDs or map changes. [Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed with 749 spans and 895 unit fragments, byte-identical rebuild and [refreshed reading copy](../commentary/reading-after.asm). The two unclassified bytes remain at $199C5 and $1CFCD. No toolkit issues found.

## Round 1 · coordinator terminal handoff · classification incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. Final checkpoint [pass-001](pass-001-verification.json) retains 37330 code and 224828 non-code bytes. No new proposals or pending phase work. [Leads](leads.json) R1-height and R1-sample remain unresolved. All ten phases and the ending through ranking were visited with [artificial routes](scenarios.json) among the tests. The earlier deferral of stages 3 and 6 is superseded. Options and natural completion remain unverified.

I checked the [rejection review](redirect/r1/review.md), [primary results](redirect/r1/check.txt), source consumers and data-to-code boundaries. At file $199C5, bank 12 $B9B5, odd phases shifted right select only the preceding five heights. Numeric fit alone cannot distinguish a spare sixth value from a return. At file $1CFCD, bank 14 $CFBD, effect 22 ends at $CBC0 + 16 × $3F = $CFB0 inclusive. That limits playback, not storage. The preceding bit runs support generic data through $CFBC, but the last byte adds a short reversal and the resulting +32 balance is not consistent across other streams. Neither transition has an independently supported trailer convention. Other isolated returns have control-flow support missing here. Neither valid RTS decoding nor absent execution settles these bytes. No concrete new test remains under these premises. Reopen for a supported transfer, consumer or matching format.

Both maps validate and match the frozen commentary inputs. The [editorial audit](../commentary/audit.json) and [current verification](../commentary/verification.json) match the current [source](../commentary/source/game.asm). A separate link of game.o compared equal to the entire original. [Reading copy](../commentary/reading-after.asm) checked against source. [Archive selections](../archive-options.json) retain the redirect plan and conclusions. The omitted draft d1/report.md is reproduced verbatim above. No archive, publication or cleanup performed. [No toolkit issues found](toolkit-issues.md).

## Round 2 · disassembly handoff · pass-001 to pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Includes 2 user-authorized Manual generic Data fallback bytes, meaning unknown. Evidence-backed subtotal remains 262158. Exact input gaps [[104901,1],[118733,1]] only. R1-height at file $199C5 and R1-sample at $1CFCD each remain ambiguous between data and RTS. Structural proof waived only here. [Conclusions](investigation.md) preserve contexts and [prior evidence](redirect/r1/review.md). No new leads, research, gameplay or execution claims. 37330 code and 224830 non-code. Header 16/0 and each 8 KiB PRG and CHR block 0–15 at 8192/0 classified/unknown.

[State](state.json) and [current map](../maps/current.json) validated and identical to [pass-002](../maps/pass-002.json). All previous annotations retained. [Byte-identical verification](pass-002-verification.json) for [source](../generated/pass-002/). Next phase is current-source commentary and editorial verification. [No toolkit issues found](toolkit-issues.md).

## Round 2 · commentary handoff · pass-002

[Prior commentary](round-1/commentary/) preserved before fresh preparation. [Readability review](../commentary/progress.md) complete for all 749 spans and 895 unit fragments. Carried 747 unchanged spans and updated the two Manual Data notes after StageHeights and SampleData. [R1-height and R1-sample](leads.json) retain unknown meanings, no new leads. [Byte-identical rebuild](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed and checked. No source ranges deferred. Final editorial acceptance pending after redirect. [No toolkit issues found](toolkit-issues.md).

## Round 2 · redirect handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified contiguous coverage in [pass-002](../maps/pass-002.json) and equality with current. Complement []. All 747 earlier regions retained plus only [[104901,1],[118733,1]] as authorized Manual Data with unknown meaning. Evidence-backed subtotal 262158. [Readability handoff](../commentary/progress.md) complete. Source hash matches [byte-identical verification](../commentary/verification.json). Only the two boundary comments changed.

Rechecked the [prior review](redirect/r1/review.md) against [primary checks](redirect/r1/check.txt) and [source notes](../commentary/uncertainties.md). R1-height at bank 12 $B9B5 fits a spare height, but the odd-phase selector covers five heights and no repeated layout identifies a sixth. R1-sample at bank 14 $CFBD lies beyond effect 22 playback ending at $CFB0. Stored extent remains uncertain given the short bit reversal and inconsistent balance across streams. Neither $60 has a supported transfer establishing RTS. No new consumer, transfer or format evidence to reopen either. [Lead pass](leads.json) added, updated and ready IDs all empty. No new experiments, gameplay claims or map edits. Final commentary acceptance next. [No toolkit issues found](toolkit-issues.md).

## Round 2 · final commentary acceptance · pass-002

[Editorial review](../commentary/editorial-audit.md) accepted the full current source. Clarified ExitSlot, bank 12 heights, movement, vacancy and sample boundaries. R1-height and R1-sample remain Manual Data of unknown meaning. No new leads, deferred source ranges or map edits. [Strict audit](../commentary/audit.json) passed all 749 spans and 895 unit fragments, [rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed and checked. [No toolkit issues found](toolkit-issues.md).

## Round 2 · coordinator terminal handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Coverage is complete under the user exception. Of 262160 bytes, 262158 have structural evidence. The only changes from pass-001 are Manual generic Data at [[104901,1],[118733,1]], meaning unknown. Neither R1-height nor R1-sample is proven resolved. The [rejection review](redirect/r1/review.md) and [primary checks](redirect/r1/check.txt) still distinguish the five selected heights and the measured playback span from possible additional storage. Neither decides between further data and an isolated RTS. No new [ready leads](leads.json) or pending phase work.

The pass-001 bank table above carries forward with two changes. PRG 12 now has 7200 code, 992 non-code and zero unknown bytes. PRG 14 has 4162 code, 4030 non-code and zero unknown bytes. Each includes one manual exception. All 749 regions have evidence or an explicit waiver. Execution coverage is unchanged from the pass-001 store and separate round 1 redirect traces. No new reachability findings.

Validated [state](state.json) and [portable map](../maps/current.json) against the input and compared them to the frozen commentary inputs. Checked [checkpoint verification](pass-002-verification.json), [strict audit](../commentary/audit.json), [final source](../commentary/source/game.asm), [verification hashes](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All 749 spans and 895 unit fragments reviewed, including coverage of all 37330 code bytes. Independently linked both object files and compared each complete image with the unchanged input. Both matched.

[Archive options](../archive-options.json) account for all 19 Markdown files across analysis and commentary under the toolkit selection rules. Prior conclusions and handoffs are retained. Only duplicated phase instructions and the draft already reproduced above are marked for omission. Rechecked the [game profile sources](gameplay.md). No archive, cleanup, publication or toolkit edits performed. [No toolkit issues found](toolkit-issues.md).
