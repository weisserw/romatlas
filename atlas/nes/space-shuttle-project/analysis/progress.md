# Disassembly progress

Initial state before round 1. Baseline and classification were pending.

## Round 1 · disassembly underway

Initialized workspace, no input checkpoint or redirect leads. Baseline pending.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. One physical gap [0x1EB29,0x1EB2C), effective 8 KiB bank 15 at $AB19..AB1B. Counts include the 16-byte header. Total code 33060, non-code 229097. 341 regions, all with evidence, editorial review pending. Accepted opcode starts 1862 (3860 instruction bytes), of which 1023 starts (2148 bytes) have natural trace support. The rest were observed only with debugger shortcuts. Untraced frames do not count.

|8 KiB bank (decimal)|code|non-code|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|9|8183|8192|0|
|2|0|8192|8192|0|
|3|9|8183|8192|0|
|4|0|8192|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|8192|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|9|8183|8192|0|
|12|0|8192|8192|0|
|13|9|8183|8192|0|
|14|0|8192|8192|0|
|15|1142|7047|8189|3|
|16|258|7934|8192|0|
|17|9|8183|8192|0|
|18|0|8192|8192|0|
|19|9|8183|8192|0|
|20|0|8192|8192|0|
|21|9|8183|8192|0|
|22|0|8192|8192|0|
|23|9|8183|8192|0|
|24|258|7934|8192|0|
|25|9|8183|8192|0|
|26|6394|1798|8192|0|
|27|6078|2114|8192|0|
|28|8192|0|8192|0|
|29|4700|3492|8192|0|
|30|5871|2321|8192|0|
|31|59|8133|8192|0|

No incoming leads. See [routes and execution gains](scenarios.json), [gameplay](gameplay.md) and [pass evidence](d1/). map.validate passed, map.save and map.export succeeded. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, image 0201456de72cc611d9143557b75e6a584336cb34d12be8dbe37301d4f2752b20 and [checkpoint map](../maps/pass-001.json) c544b05606b10593bf16663388a3e801fe0c465962eeacd561ba51598a84efc4. [Source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

Natural title, admission, mission briefing and boarding were verified. The built-in directional sequence enabled Select bypass. Artificial routes reached later orbital systems, reentry, landing approach, newspaper, code and congratulations scenes. No full natural playthrough claimed. See [D1 evidence and handoff](investigation.md#d1-evidence-and-handoff) and [input checklist](scenarios.json). First pass stopped with the isolated audio prefix awaiting structural review. Next full-source commentary, then redirect. Baseline and pass verification are independent of execution coverage.

### Coordinator · round 1 commentary underway

Input pass-001, verification passed. No redirect leads consumed or produced. Three-byte audio question reserved for redirect.

### Round 1 · commentary complete on pass-001

All classified source reviewed, including 33060 code and 229097 other bytes. Three bytes [0x1EB29,0x1EB2C) still unknown with a boundary note. No changes to structural maps, scenarios or accepted execution coverage. [Review and scope](../commentary/progress.md), [listing](../commentary/source/game.asm), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). Fresh rebuild byte-identical, source SHA-256 27bc1d357d428ee0972984f7d16af6818459e3d54f89caa4011792c81a4efccb. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Editorial acceptance pending. Redirect should investigate the [audio prefix](../commentary/uncertainties.md) using the newly identified indexed clear through $06DF inclusive.

### Coordinator · round 1 redirect underway

Input pass-001 and verified round 1 commentary. No existing ready leads. Investigate the three-byte prefix and evaluate terminal evidence.

### Round 1 · redirect on pass-001

[R1-01 ready](leads.json) for independent Static code review of [0x1EB29,0x1EB2C) at $AB19, [14,15,30,31]. [R1 evidence and handoff](redirect/r1/review.md) combines the only three established absolute ROR instructions, reset endpoint and shared register save contract. Three bytes proposed, zero accepted here. No other residuals or productive independent avenues. Unchanged [verified map](pass-001-verification.json) and [commentary](../commentary/verification.json). 33060 code, 229097 non-code, 3 unknown. Execution and [milestones](scenarios.json) unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blocker.

### Coordinator · round 2 disassembly underway

Input pass-001 with R1-01 awaiting independent review. Reuse existing scenario evidence.

## Round 2 disassembly · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural coverage complete. 33063 code, 229097 non-code including header, 342 regions with evidence. [R1-01 verified](d2/review.md), +3 Static code bytes at $AB19 in [14,15,30,31]. No known caller or meaning for the bit. All prior regions preserved. No further ready leads. Reused [D1 scenarios](scenarios.json) with 1862 traced starts (3860 bytes), including 1023 natural starts (2148 bytes). No new fetches or state edits.

|8 KiB bank (decimal)|code|non-code|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|9|8183|8192|0|
|2|0|8192|8192|0|
|3|9|8183|8192|0|
|4|0|8192|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|8192|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|9|8183|8192|0|
|12|0|8192|8192|0|
|13|9|8183|8192|0|
|14|0|8192|8192|0|
|15|1145|7047|8192|0|
|16|258|7934|8192|0|
|17|9|8183|8192|0|
|18|0|8192|8192|0|
|19|9|8183|8192|0|
|20|0|8192|8192|0|
|21|9|8183|8192|0|
|22|0|8192|8192|0|
|23|9|8183|8192|0|
|24|258|7934|8192|0|
|25|9|8183|8192|0|
|26|6394|1798|8192|0|
|27|6078|2114|8192|0|
|28|8192|0|8192|0|
|29|4700|3492|8192|0|
|30|5871|2321|8192|0|
|31|59|8133|8192|0|

[Internal validation, save and export](d2/result.txt) passed. [Validated checkpoint map](../maps/pass-002.json) SHA-256 00e6c95440b7414a242becc6857796f584b959242908362c8944ab6120b5d51b. [Generated assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) SHA-256 0201456de72cc611d9143557b75e6a584336cb34d12be8dbe37301d4f2752b20. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blocker. Overall completion pending current-source commentary, editorial review and final verification. Update the old unknown note and retain reachability limits.

### Coordinator · round 2 commentary underway

Input pass-002 verified, R1-01 accepted as static. Carry forward C1 review, reconcile source and finish editorial checks for final acceptance.

### Round 2 · final commentary on pass-002

[Editorial handoff](../commentary/progress.md) and [audit](../commentary/audit.json) complete for 342 regions and 684 unit records. 33063 code, 229097 non-code, zero unknown or deferred bytes. R1-01 described with static reachability limits, procedure tick alias corrected. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Preserved [pass-001 commentary](round-1/commentary/progress.md). No map, route or execution changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers or new structural leads.

### Coordinator · round 2 redirect underway

Input pass-002 with audited C2 and R1-01 accepted. Zero unknown. Check remaining questions for conflicts before terminal handoff.

### Round 2 redirect · pass-002 terminal handoff

[Review](redirect/r2/review.md) confirmed 342 annotated regions, 33063 code and 229097 non-code, zero unknown. [Static playback checks](redirect/r2/check.txt) explain reads across recording boundaries without changing storage roles. [Leads](leads.json) added and updated none. R1-01 verified in D2. Zero bytes proposed or accepted in redirect. [C2 audit](../commentary/audit.json), [checkpoint](pass-002-verification.json), [scenarios](scenarios.json) and execution counts unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Return for coordinator completion checks.

### Round 2 · post-redirect editorial acceptance

[Playback commentary](../commentary/progress.md#round-2-editorial-correction-after-redirect) updated on pass-002. [R2 static checks](redirect/r2/check.txt) reproduced exactly. [Final audit](../commentary/audit.json) verified byte identity for source 371ee583e607ca923309789ec25e815fc57a135f86edb071f8b4c69c4cb875c0 and refreshed the [reading copy](../commentary/reading-after.asm). All 342 regions, 684 records reviewed. Counts and execution unchanged. No blockers. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator terminal handoff · round 2 · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. [State](state.json), [map](../maps/current.json), [checkpoint](../maps/pass-002.json) and frozen commentary inputs match. Both validators passed. The 342 annotated regions partition the image into 33063 code and 229097 non-code bytes including the header. [R1-01](d2/review.md) verified statically, no open [leads](leads.json) after [R2](redirect/r2/review.md). [Scenarios](scenarios.json) establish 1862 traced instruction starts including 1023 natural. No claim of a natural victory, audio prefix caller or exact audible tails.

[Checkpoint rebuild](pass-002-verification.json), [commented source rebuild](../commentary/verification.json) and [final audit](../commentary/audit.json) were byte-identical. The [reading copy](../commentary/reading-after.asm) matches the source apart from wrappers. All 684 unit records reviewed. R2 checks reproduced following the [editorial correction](../commentary/progress.md). See [uncertainties](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the two redirect plans and reviews, D2 decision and prior commentary handoffs. Only three superseded copies of phase instructions are marked for omission. All 19 Markdown files accounted for under the selection contract. No archive, cleanup or publication performed. 20 GiB free, no scratch directory at handoff.
