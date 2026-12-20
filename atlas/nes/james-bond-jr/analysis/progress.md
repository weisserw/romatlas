# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no prior checkpoint or lead IDs. Inspect and baseline pending.

## Round 1 disassembly handoff

ROM classification: 99.63% (261199 / 262160 bytes classified; 961 bytes unknown).
Incomplete. 51214 code and 209985 data including header, text and CHR. 1442 regions, 1442 with evidence. Execution samples cover 7530 unique physical instruction starts and 16388 instruction bytes including artificial runs. Editorial review pending.

|Physical unit|Code|Data|Classified|Unknown|Sampled bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|7300|892|8192|0|1935|
|PRG 1|7351|791|8142|50|2018|
|PRG 2|5548|2632|8180|12|457|
|PRG 3|7128|530|7658|534|1019|
|PRG 4|2882|5261|8143|49|2107|
|PRG 5|74|8118|8192|0|20|
|PRG 6|0|8192|8192|0|0|
|PRG 7|167|8025|8192|0|0|
|PRG 8|2146|6045|8191|1|911|
|PRG 9|586|7605|8191|1|103|
|PRG 10|0|8192|8192|0|0|
|PRG 11|555|7637|8192|0|101|
|PRG 12|0|8192|8192|0|0|
|PRG 13|1987|6124|8111|81|616|
|PRG 14|8090|40|8130|62|3630|
|PRG 15|7400|621|8021|171|3471|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|0|

Half-open physical gaps [unknown.json](d1/unknown.json). See [scenarios](scenarios.json) and [evidence](d1/evidence.md). No assigned leads. Validation succeeded and both [first](pass-001-verification.json) and [extended](pass-001b-verification.json) checkpoints rebuilt byte-identically. Current map [pass-001b](../maps/pass-001b.json) and [source](../generated/pass-001b). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001b. Disassembly consumed and produced no lead IDs. Coordinator verified classification totals and checkpoint hashes and reported percentage.

## Round 1 commentary handoff

[Current-source review](../commentary/progress.md) complete on pass-001b. [Verification](c1/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No change to classification or sampled coverage. 961 unknown bytes remain. Redirect lead [C1-actor-pair](c1/leads.md) includes a potential four-byte data conflict at file $7C28. Editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found in this phase.

## Round 1 — redirect active

Input pass-001b and C1-actor-pair. Commentary consumed no IDs.

## Redirect 1 on pass-001b

[Findings and reproducer](redirect/r1/findings.md), [leads](leads.json), [scenarios](scenarios.json). Compared both actor slots beyond the traversal guard, recovered contact split table, reviewed residual contracts and matched short fragments across routines. Three additional artificial scenarios reached two puzzle modes and the second quest ending transition. No new physical fetch gaps. Combined ready batch C1-actor-pair plus R1-actors, R1-contact, R1-puzzle, R1-sound, R1-fixed and R1-tails spans 961 unknown and 4 conflicting data bytes. Independent disassembly validation pending, especially $E904 and isolated tails. No map edits.

## Round 2 — disassembly active

Redirect 1 left pass-001b unchanged, previous byte verification stands. Review the seven IDs above against primary evidence.

## Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Structural classification complete. 52179 code and 209981 data including header, text and CHR. 1474 regions, 1474 with evidence. Execution samples cover 8066 unique physical instruction starts and 17534 instruction bytes including artificial runs. Editorial review pending.

|Physical unit|Code|Data|Classified|Unknown|Sampled bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|7300|892|8192|0|1952|
|PRG 1|7401|791|8192|0|2633|
|PRG 2|5560|2632|8192|0|457|
|PRG 3|7666|526|8192|0|1019|
|PRG 4|2931|5261|8192|0|2239|
|PRG 5|74|8118|8192|0|20|
|PRG 6|0|8192|8192|0|0|
|PRG 7|167|8025|8192|0|0|
|PRG 8|2147|6045|8192|0|911|
|PRG 9|587|7605|8192|0|103|
|PRG 10|0|8192|8192|0|0|
|PRG 11|555|7637|8192|0|180|
|PRG 12|0|8192|8192|0|0|
|PRG 13|2068|6124|8192|0|617|
|PRG 14|8152|40|8192|0|3927|
|PRG 15|7571|621|8192|0|3476|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|0|

Verified C1-actor-pair, R1-actors, R1-contact, R1-puzzle, R1-sound, R1-fixed, R1-tails. All 961 gap bytes plus four reclassified bytes at file $7C28 are Static code. No gaps. [Review](d2/review.md), [outcomes](leads.json), [scenarios](scenarios.json). Reused all d1 accepted samples and three redirect windows across four missions, puzzles, quest transition, ending and credits. No new experiments or reachability claims. Normal victory remains unverified. Short tails have group evidence only, retain uncertainty during commentary.

Internal validation and stock checkpoint succeeded. State, [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) agree. [Generated source](../generated/pass-002) rebuilt [byte-identically](pass-002-verification.json). Next review all changes for readability. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-002. Coordinator verified counts and checkpoint hashes and reported classification. Carry forward pass-001b review by range.

## Round 2 — commentary handoff and redirect active

[Readability review](../commentary/progress.md) completed on pass-002 with all seven verified IDs incorporated, no new IDs. [Verification](c2/verification.json) byte-identical and reading copy refreshed. Prior review retained under round-1/commentary. Redirect starts from pass-002 and empty unknown complement.

## Round 2 redirect handoff

Pass-002 unchanged. [Structural checks and contact dispatch](redirect/r2/findings.md) resolve conditional R1-contact selectors for editorial review. No structural conflicts, zero unknown, zero proposed or newly accepted bytes. [Leads](leads.json) retain seven verified, none ready. Reused [progression](scenarios.json). Final editorial audit and verification next. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — final editorial acceptance active

Input pass-002 and redirect 2 contact finding. No open structural IDs. Preserve map and recheck current source, review and document inventory.

## Round 2 terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) remains final. 52,179 code and 209,981 non-code bytes. All 1,474 annotated intervals have evidence and partition the image. The store, exported map, checkpoint and frozen commentary inputs match SHA-256 7ed8f7dbf3f5875743f9c82a509567f9647897eec1809cf2b00225a80c5d9369. Both store and map validation passed. [Checkpoint verification](pass-002-verification.json) and [commentary audit](../commentary/audit.json) matched the original byte for byte. Verified current source digests and [expanded reading copy](../commentary/reading-after.asm) against [assembly](../commentary/source/game.asm). [Final editorial review](../commentary/editorial-audit.md) incorporated R1-contact refinements, with 1,474 reviewed regions and 2,057 unit records, no pending ranges or new IDs.

All seven [leads](leads.json) verified. See [last redirect](redirect/r2/findings.md), [structural judgments](d2/review.md) and [remaining uncertainties](../commentary/uncertainties.md). Sampled execution covers 17,534 instruction bytes including [artificial scenarios](scenarios.json). The spare returns are static group inferences. Normal victory and natural selection of several handlers remain unverified. No toolkit issues found in these passes. [Report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 21 Markdown files under analysis and commentary against the toolkit selection contract. Eight additional evidence and handoff documents are selected. Only three superseded copies of round-one worker instructions are marked for omission. The game entry uses the [US cartridge identification and gameplay research](gameplay.md). No archive, publishing or cleanup performed. Handoff disk check found 23 GiB free and no scratch directory.
