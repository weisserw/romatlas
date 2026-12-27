# Disassembly progress

Initial workspace note (superseded) — Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress
Initialized workspace, no input checkpoint or leads. Baseline pending. Sequential worker assigned prompts/disassembly.txt.

## Pass 001 · initial structural disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal region union checked for contiguous non-overlap and known kind, all 854 regions carry evidence. PRG rows use physical 8 KiB indices, CHR rows use 4 KiB. Observed is a code subset including artificial execution. 5870 opcode starts sampled, 14127 classified. No supplied leads or retries. Independent commentary and final audit pending. Internal map.validate OK, [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, [stock map](../maps/pass-001.json), [local assembly](../generated/pass-001/game.asm). See [structural notes](r1-evidence.md), [routes](scenarios.json), [gameplay](gameplay.md) and [toolkit issues](toolkit-issues.md) (NES-01 suspected input API mismatch, workaround verified, no blocker).

|Bank|Code|Data incl. image|Observed|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 00|0|8192|0|8192|0|
|PRG 01|0|8192|0|8192|0|
|PRG 02|0|8192|0|8192|0|
|PRG 03|0|8192|0|8192|0|
|PRG 04|5443|2749|1768|8192|0|
|PRG 05|0|8192|0|8192|0|
|PRG 06|5443|2749|1217|8192|0|
|PRG 07|0|8192|0|8192|0|
|PRG 08|1227|6965|347|8192|0|
|PRG 09|0|8192|0|8192|0|
|PRG 10|5443|2749|1663|8192|0|
|PRG 11|0|8192|0|8192|0|
|PRG 12|772|7420|762|8192|0|
|PRG 13|5363|2829|2062|8192|0|
|PRG 14|5220|2972|3503|8192|0|
|PRG 15|1129|7063|1015|8192|0|
|CHR 00|0|4096|0|4096|0|
|CHR 01|0|4096|0|4096|0|
|CHR 02|0|4096|0|4096|0|
|CHR 03|0|4096|0|4096|0|
|CHR 04|0|4096|0|4096|0|
|CHR 05|0|4096|0|4096|0|
|CHR 06|0|4096|0|4096|0|
|CHR 07|0|4096|0|4096|0|
|CHR 08|0|4096|0|4096|0|
|CHR 09|0|4096|0|4096|0|
|CHR 10|0|4096|0|4096|0|
|CHR 11|0|4096|0|4096|0|
|CHR 12|0|4096|0|4096|0|
|CHR 13|0|4096|0|4096|0|
|CHR 14|0|4096|0|4096|0|
|CHR 15|0|4096|0|4096|0|
|CHR 16|0|4096|0|4096|0|
|CHR 17|0|4096|0|4096|0|
|CHR 18|0|4096|0|4096|0|
|CHR 19|0|4096|0|4096|0|
|CHR 20|0|4096|0|4096|0|
|CHR 21|0|4096|0|4096|0|
|CHR 22|0|4096|0|4096|0|
|CHR 23|0|4096|0|4096|0|
|CHR 24|0|4096|0|4096|0|
|CHR 25|0|4096|0|4096|0|
|CHR 26|0|4096|0|4096|0|
|CHR 27|0|4096|0|4096|0|
|CHR 28|0|4096|0|4096|0|
|CHR 29|0|4096|0|4096|0|
|CHR 30|0|4096|0|4096|0|
|CHR 31|0|4096|0|4096|0|
|Total|30040|232120|12337|262160|0|

## Round 1 · commentary in progress
Input pass-001, validated, byte-identical. Coordinator checked complete physical partition and reported percentage. See r1-evidence.md. No incoming redirect leads.

## Round 1 · commentary handoff

[Source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) cover all 262160 bytes of pass-001. No classification changes or remaining source ranges. [Review](../commentary/review.json) completed for 721 code, 101 data and 32 image regions. [Verification](../commentary/verification.json) byte-identical. See [scope](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md), especially the possible overlap of light sample indices with the mode dispatcher. No new runtime scenarios. No new [toolkit findings](toolkit-issues.md), one existing suspected controller issue with workaround, no blocker. Redirect and final editorial acceptance pending.

## Round 1 · redirect in progress
Input pass-001 unchanged. Commentary handoff in [progress](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md). No existing lead IDs. Review light-sensor range and other supported avenues.

## Round 1 · redirect handoff

[Research and results](redirect/r1-static/handoff.md) on unchanged pass-001. Empty unknown complement. [R1-motion](leads.json) ready for independent review of 15 misclassified bytes using masked index bounds and speed contracts. No bytes accepted this phase. R1-actors corrects ambush pointer layout for commentary, R1-light establishes nominal timing only. [Toolkit](toolkit-issues.md) unchanged, one suspected input bug, no blocker. Next disassembly, commentary, redirect.

## Round 2 · disassembly in progress
Input pass-001 and R1-motion. Check related Data evidence for R1-actors.

## Pass 002 · disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Map](../maps/pass-002.json) validated internally and [checkpoint rebuilt byte-identically](pass-002-verification.json). Contiguous 856 evidence-bearing regions. Header 16/0 classified/unknown. Each PRG 00–15 has 8192/0 and each CHR 00–31 has 4096/0. Pass 001 bank table applies except PRG 13 now has 5378 Code and 2814 Data. Total 30055 Code, 232105 other including images. Observed unchanged at 12337. Disk 22 GiB free, scratch 20K.

[Leads](leads.json) verified by [independent checks and edits](pass2.py) with [redirect evidence](redirect/r1-static/handoff.md). Hex ranges half open, physical including header.

- R1-motion [1ACC4,1ACD3) is Static Code in [12,13,14,15]. AC3D and AC6A mask both indices to 0..15, limiting the staircase to [1ACA4,1ACB4). The next 16 bytes negate it elementwise with no proven consumer. ACB4 begins ten instructions, two comparisons on option preset $9D initialized to 2 and cycled through 0..4, returning A doubled by default, quadrupled at 1 or scaled by eight at 2. Both branches land on exact shift sequences ending in RTS and ACC3 independently has four callers. Another constants row fails to explain the preset, exits and shared target. No ACB4 caller established.
- R1-actors [6,7,14,15]. 950A–9559 copies 16 consecutive bytes from 95EB+Y. At Y zero [D5FB,D60B) matches fight.ram D0..DF exactly, then spawn pointers. Correct ambush commentary using redirect bounds. Region 275 stays Data. No claim for forced nonzero mission.
- R1-light fixed 14. C560 polls up to seven pages and C597 adds X:Y to C82D. At indices 1788..1791 this reaches [1CF39,1CF3D), still Observed dispatcher code. C5A6 tests FF for timeout. The nominal 13-cycle miss plus six per completed page permits overlap, actual peripheral response unknown. Region 677 remains Data.
- Reused [routes](scenarios.json) across six stages, ambush, retry and artificial escape. No new runtime runs. No distinct boss or credits transition identified, repeated loop play cannot answer device behavior or static entry intent. No further actionable structural lead. Preserve caller and device uncertainty unless new evidence emerges. Next commentary then redirect. [Toolkit issues](toolkit-issues.md) unchanged, one suspected NES-01 controller bug with workaround, no blocker.

## Round 2 · commentary in progress
Input pass-002, verified. Carry pass-001 review with R1-motion, R1-actors and R1-light corrections.

## Round 2 · commentary handoff
Resumed at the [completed worker handoff](../commentary/progress.md). Input and output pass-002, frozen map and state identical. All 856 regions and 1253 unit fragments reviewed, R1-motion, R1-actors and R1-light integrated, no new leads. [Verification](../commentary/verification.json) matches source and ROM, reading copy current. [Uncertainties](../commentary/uncertainties.md) retained. NES-01 unchanged, no blocker.

## Round 2 · redirect in progress
Input pass-002, no pending classification proposal. Check residual questions against the current commentary.

## Round 2 · redirect handoff

Pass-002 unchanged. [Investigation and review](redirect/r2-frames/handoff.md) confirms empty unknown complement, seven scenery grid bounds, Ambush frame-count counterexample and two previously skipped [combat milestones](scenarios.json). [R2-waves](leads.json) ready for independent review of 1190 bytes of Static Code with artificial instruction evidence. No classification changes accepted here. [NES-01](toolkit-issues.md) unchanged. Next disassembly, commentary and redirect.

## Round 3 · disassembly in progress
Input pass-002. Review R2-waves execution provenance from round 2 redirect.

## Pass 003 · disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-003.json) agree byte by byte on kinds and provenance. 919 contiguous evidence-bearing regions, validation successful and [rebuild byte-identical](pass-003-verification.json). Structural coverage complete, commentary and final editorial review pending. Code 30055 (13527 Observed including artificial scenarios, 16528 Static), Data 101033, Image 131072. Pass 001 per-bank table applies with the following replacements. Each PRG 00–15 remains 8192 classified and zero unknown, each CHR 00–31 4096 and zero, header 16 and zero.

|PRG|Code|Data|Observed|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|04|5443|2749|2316|8192|0|
|10|5443|2749|2253|8192|0|
|13|5378|2814|2062|8192|0|
|14|5220|2972|3555|8192|0|

[R2-waves](leads.json) verified. [Independent check](pass3.py) decoded from original map boundaries with analysis.decode, compared opcodes to immutable backing, checked every instruction byte against the CPU windows and both [saved aggregates](redirect/r2-frames/handoff.md). Emulator traversal sources record current and previous instruction locations, so use distinct starts only. [Summaries](redirect/r2-frames/quick.txt) agree at 1445 physical starts each, 1824 combined, no aggregate drops. Detail capacity zero. All 540 newly evidenced starts match the 47 proposed spans. [Annotated spans](pass3.txt) merge two adjacent pieces at physical 1C531 into one. The only byte-level change is 1190 Static Code bytes promoted to Observed. Jungle [10,11,14,15] adds 590, Airport [4,5,14,15] adds 548 and [12,13,14,15] adds 52 in fixed 14. Only the initial three neutral frames after artificial state edits count. No natural reachability claim or reason to replay these traces.

For commentary use [strip bounds](redirect/r2-frames/strips.txt) for all seven scenery sets, leaving four bytes each at 192D0 and 1A130 unselected. Ambush kind 5 has fourteen drawing pointers before DADA despite eight count bytes. Do not infer an eighth pair. Carry the paired Jungle spawn, B result and Airport leader activation from [wave results](redirect/r2-frames/handoff.md). Helicopter defeat unproven. Reused [progression](scenarios.json) through all stages, Ambush, retry, special encounters and successful escape. No separate credits path or further substantial structural lead identified. Additional difficulty loops would repeat covered systems. [NES-01](toolkit-issues.md) remains one suspected controller bug with workaround and no blocker. Disk 22 GiB free, scratch 20K before handoff note. Next commentary then redirect.

## Round 3 · commentary in progress
Input pass-003 verified. Carry R2-waves, strip bounds and frame exception from round 2.

## Round 3 · commentary complete

[Handoff](../commentary/progress.md) covers all 919 regions, no pending readability ranges. [Verification](../commentary/verification.json) byte-identical and reading copy refreshed. [Residual semantics](../commentary/uncertainties.md) include unselected scenery tails, drawing aliases and conditional wave outcomes. No new structural issue. One suspected controller bug [NES-01](toolkit-issues.md), no blocker. Next redirect, final audit reserved.

## Round 3 · redirect in progress
Input pass-003, R2-waves integrated. Review remaining questions against the current source.

## Round 3 · redirect handoff

Pass-003 unchanged, 262160 classified, zero unknown and zero proposed or accepted changes. [Review](redirect/r3-bounds/handoff.md) tests drawing extents against piece counts and scenery tails against indexed definitions. Carry the 71 Jungle drawings and duplicate Dump definition into final editorial review. [Leads](leads.json) has no ready entries. [Scenarios](scenarios.json) retained, no helicopter defeat claim. NES-01 suspected, workaround available, no blocker. Next final editorial audit and verification.

## Round 3 · final editorial acceptance in progress
Pass-003 unchanged. Coordinator inspected the rejection review and reproduced the drawing and tail checks. No competing role or open structural lead. Apply supported commentary updates and audit.

## Round 3 · terminal handoff · whole-ROM structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Input and output [pass-003](../maps/pass-003.json). [Final validation and per-bank counts](current-audit.json) match the current portable map, internal state and both frozen commentary inputs. The 919 evidence-bearing regions partition the file, including the header. Code 30055, Data 101033, Image 131072. Observed code 13527 includes artificial conditions. The generated checkpoint and [commented assembly](../commentary/source/game.asm) each rebuilt byte-identically. [Editorial audit](../commentary/editorial-audit.md) and [verification](../commentary/audit.json) passed with all 1331 unit fragments reviewed. Checked source references and refreshed [reading copy](../commentary/reading-after.asm).

[Leads](leads.json) R1-motion, R1-actors, R1-light and R2-waves verified, no pending proposal. Coordinator reproduced the [final drawing and tail tests](redirect/r3-bounds/handoff.md) before editorial edits. Exact Jungle tiling supports local array bounds. Conflicting Airport and Dump lengths preclude extending that model to all graphics. Matching a spare definition does not demonstrate selection. These are Data under either interpretation. [Remaining uncertainties](../commentary/uncertainties.md) include peripheral response, some artwork and the staged helicopter miss. [Routes](scenarios.json) include all six missions and an assisted escape. No claim of natural completion or full hardware compatibility.

[Document selection](../archive-options.json) keeps investigation plans, evidence, historical commentary handoffs and conclusions. Omissions are superseded instruction copies and a verbatim duplicate of the pass-003 handoff. No archive, publication or cleanup performed. [Toolkit issues](toolkit-issues.md) lists one suspected controller bug with workaround, no blocker. Disk 22 GiB free, scratch 24K.
