# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect 1

[Static checks and gameplay experiments](redirect/r1/findings.md) for pass-001b. All 32 gaps and one data conflict proposed for independent review in [seven leads](leads.json). Same classification counts until validated. [Additional routes](scenarios.json) cover both puzzle modes and second quest encounter to ending. No further productive avenues identified on this input.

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

## Round 2 redirect handoff

Pass-002 unchanged. [Structural checks and contact dispatch](redirect/r2/findings.md) resolve conditional R1-contact selectors for editorial review. No structural conflicts, zero unknown, zero proposed or newly accepted bytes. [Leads](leads.json) retain seven verified, none ready. Reused [progression](scenarios.json). Final editorial audit and verification next. [Report](toolkit-issues.md) — no toolkit issues found.
