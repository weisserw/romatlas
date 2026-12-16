# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace 0c467bbf, no prior checkpoint or leads. Baseline and pass verification pending.

## Pass 001 — first disassembly, incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

29722 code and 232432 non-code. All 142 annotations carry evidence, with static structural provenance. Natural and edited sample windows are in [scenarios.json](scenarios.json). 5453 distinct instruction bytes in ordinary play windows and 5816 in artificial windows, 7478 combined. 2025 only in artificial windows. All sample starts and operands lie in Code. Counts are independent of static inference.

|Physical area|Code|Data including images and padding|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|5665|2526|1|
|PRG 2|0|8192|0|
|PRG 3|1015|7177|0|
|PRG 4|0|8192|0|
|PRG 5|84|8108|0|
|PRG 6|0|8192|0|
|PRG 7|1995|6197|0|
|PRG 8|0|8192|0|
|PRG 9|485|7707|0|
|PRG 10|0|8192|0|
|PRG 11|3711|4479|2|
|PRG 12|1801|6391|0|
|PRG 13|0|8192|0|
|PRG 14|8132|59|1|
|PRG 15|6834|1356|2|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

Remaining physical offsets (hex) are 02DB7, 16916, 175F8, 1D6AC, 1E156, 1E5D1. All six are isolated $60 bytes. See [investigation](investigation.md) for boundary and callback questions. No incoming lead IDs. No automatic claim that isolated returns are executable.

The [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. map.validate, map.save and map.export succeeded, then python3 run.py checkpoint pass-001 validated [the exact map](../maps/pass-001.json), regenerated [game.asm](../generated/pass-001/game.asm) and confirmed SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f. No commentary or editorial review in this pass. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Gameplay notes](gameplay.md) and [investigation](investigation.md) preserve ordinary and patched routes, aggregate limits and static paths. [Vector discovery](d1/discovery.json), [map recipe](d1/classify.py), [scenarios](scenarios.json) and [execution accounting](d1/report.py) cover the batch. The final two natural captures postdate annotation and added zero bytes outside Code. Next inspect six isolated potential returns and review all current source in the assigned phases.

## Round 1 — commentary active

Pass 001 verified. No lead IDs consumed or produced. Six isolated bytes remain for redirect. Current-source review begins from maps/pass-001.json.

## Round 1 — commentary handoff

Complete current-source readability for pass-001. [Commentary progress](../commentary/progress.md) records 148 reviewed entries, 578 reviewed units, final byte-identical [verification](../commentary/verification.json) and the refreshed [reading copy](../commentary/reading-after.asm). The input, map and state are unchanged. No new execution scenarios or structural changes. Six isolated bytes remain unresolved. [Redirect questions](../commentary/uncertainties.md) give their exact views, stack and branch evidence and remaining checks. No toolkit issues found in commentary. [Toolkit report](toolkit-issues.md). Whole-ROM classification and final editorial acceptance remain open.

## Round 1 — redirect active

Input pass-001 and reviewed source 2c9ceadb. No existing lead IDs. Review six isolated bytes and commentary questions.

## Round 1 — redirect handoff

Pass-001, reviewed source 2c9ceadb. [Plan](redirect/r01-tails/plan.md), [investigation and rejection review](redirect/r01-tails/result.md), [lead list](leads.json). New R01-01 ready for independent disassembly review. The paired 32-byte direction selectors and eight aligned downstream installers support one redundant static RTS at file $1D6AC, CPU $D69C fixed bank 14. Both failed tests still go to $D6BC. R01-02 through R01-06 blocked on distinguishing an isolated return from a gap at $02DB7, $16916, $175F8, $1E156, $1E5D1. Six bytes remain unknown, one proposed, zero accepted in redirect. No changes to map, source or state.

[Edited scenarios](scenarios.json) add lower map movement and eighth-contact through results callback and terminal screen. Combined samples cover 8742 distinct code bytes. [Static comparisons](redirect/r01-tails/check.txt) include the 42 rewards, 14 matching weight sums and return population. No toolkit issues found. [Report](toolkit-issues.md).

## Round 2 — disassembly active

Input pass-001, lead R01-01 ready. Reuse R01-02–06 comparisons and gameplay evidence.

## Pass 002 — disassembly incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

|Area|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|5665|2526|8191|1|
|PRG 2|0|8192|8192|0|
|PRG 3|1015|7177|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|84|8108|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|1995|6197|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|485|7707|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|3711|4479|8190|2|
|PRG 12|1801|6391|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|8133|59|8192|0|
|PRG 15|6834|1356|8190|2|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

29,723 code and 232,432 non-code bytes across 143 evidence-backed Static annotations. [Independent checks](d2/verify.py) confirm all 142 earlier entries are unchanged. [Existing samples](scenarios.json) cover 5,453 ordinary and 7,096 edited instruction bytes, 8,742 distinct combined, 3,289 exclusive to edited windows. Rechecked every sampled offset against its effective slot and every instruction extent against Code. Reused ordinary castle, pipe and city routes and edited later city, tools, encounter, [ending and map movement](redirect/r01-tails/result.md). No new gameplay or fetch claims. More direction changes cannot change the two branch displacements.

[R01-01](leads.json) verified. The [prior check](redirect/r01-tails/check.py) reproduced [its output](redirect/r01-tails/check.txt) exactly. Independent inspection of the pose test and its +32 branch fixes starts $D67D/$D69D. Four tests each use masks 8/4/2/1. Corresponding destinations differ by 44 and install frames in two groups of four 11-byte routines, reusing the horizontal frame and reflecting left alone. The second selector ends in a targeted RTS immediately before the independently called three-marker test at $D6BD. Both groups leave the caller stack intact. These constraints predict the first selector's matching final RTS at file $1D6AC, fixed $D69C [null,null,14,15], more specifically than a coincidental data separator. Both failures at $D697/$D6B7 go to $D6BC and successful down tests tail-jump. No demonstrated entry to $D69C. Adjacent code, destinations and frame data already mapped.

R01-02 through R01-06 remain blocked respectively at file $02DB7, $16916, $175F8, $1E156, $1E5D1. Reused [sibling and setter comparisons](redirect/r01-tails/result.md). The door and animation siblings omit the extra return, hall callbacks bracket the byte, results transfers abandon the stack, and layer restoration requires PLA/TAX. None predicts a matching final slot. A separate exit or interstitial byte remains possible for each. Reopen for an independent handler pattern or address producer. No generic non-code run or other ready lead.

[Annotation](d2/annotate.py) loaded pass-001, added ID 143, validated, saved and exported. python3 run.py checkpoint pass-002 validated the [map](../maps/pass-002.json), generated [source](../generated/pass-002/game.asm) and [verified byte identity](pass-002-verification.json). Map SHA-256 4c633dd232dbd204c0f6a72129cf1c95d0e0b44afdaf8b6d12b2d5ea8fab473c. Next review current source including RoutePoseSpareReturn and revise the earlier unknown note. Editorial review outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk available 24 GiB, scratch 11 MiB before and after.

## Round 2 — commentary active

Input pass-002, accepted R01-01. Preserve round 1 and carry valid review.

## Round 2 — redirect active

Input pass-002 and refreshed commentary. Review residual R01-02 through R01-06 against the accepted matched return and independent one-byte boundary population.

Round 2 commentary handoff for pass-002 used no new leads. [Review](../commentary/progress.md) covers 148 regions and 585 units. [Verified](../commentary/verification.json) byte-identical source 074efdcdd1e8 and refreshed reading copy, no deferred readability ranges. Redirect now active.

## Round 2 — redirect handoff, incomplete

Verified pass-002, map and state 4c633dd232db, commentary 074efdcdd1e8. [Boundary investigation and rejection review](redirect/r02-boundaries/result.md) compared every physical interruption between code spans and suffix controls with the newly accepted matched pose return. All five singletons are $60, but the local comparison routines do not independently predict those slots. Even the two matching eight-byte callback shapes have a third counterpart with no extra RTS. Reused [gameplay through results](scenarios.json). No new execution claims. [R01-02 through 06](leads.json) updated, all blocked. Zero proposed or newly accepted. No ready leads. The previous pass-002 bank counts remain current, 29,723 Code and 232,432 non-code, 262,155 of 262,160 classified. Unknown one byte each at file $02DB7, $16916, $175F8, $1E156 and $1E5D1. Current source reviewed and byte-identical. Final editorial audit outstanding. Free space 24 GiB, scratch 11 MiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — coordinator rejection review and final editorial acceptance

Reviewed [the decision](redirect/r02-boundaries/result.md), its [population and suffix scan](redirect/r02-boundaries/check.py), [comparisons](redirect/r02-boundaries/check.txt), [branch and setter evidence](redirect/r01-tails/check.txt) and the five neighborhoods in source. The accepted twin has an independent stride and a targeted counterpart. No comparable boundary predicts an extra slot after either door or actor transfer, the hall return or results restart. The layer path specifically needs a saved X restored. It does not exclude a separate entry. Negative reference checks cover particular addressing methods only. Restricting the population to isolated exits selects for the return opcode. The matching short callbacks have a counterexample, and inert remnants explain the same values without requiring a data lookup. Neither generic data nor spare code is established. No concrete revised test or unfinished gameplay route with a credible discriminating result remains. Accept terminal incomplete classification on pass-002. Final editorial audit and verification pending.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The percentage rounds up. The internal map covers 29,723 Code, 131,072 Image, 95,628 Data, 5,717 Padding and 15 Text bytes. The only holes are $02DB7, $16916, $175F8, $1E156 and $1E5D1. [Lead history](leads.json) records R01-01 accepted and R01-02 through R01-06 unresolved. No ready leads or pending phase work after [rejection review](redirect/r02-boundaries/result.md). Reopen on evidence discriminating a specific slot, such as a matching complete handler or an address producer. Execution samples remain 8,742 distinct instruction bytes across ordinary and edited routes. The edited finish does not establish natural completion.

[Checkpoint](pass-002-verification.json), internal store and portable map validation passed. Both live files and frozen baselines match the pass-002 map hash. [Final editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed byte-identically for source acfc2a713c665abfde0dd94b80fdb9d7883a029c444234bd1bcd9c89121310c5. All 148 regions and 585 units are reviewed. Confirmed a contiguous inventory, source labels and the [reading copy](../commentary/reading-after.asm) against the current source. See [editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md). No toolkit issues found. [Report](toolkit-issues.md).

[Archive options](../archive-options.json) preserve both redirect plans and results and the prior commentary handoff and uncertainties. The three omitted documents are identical copies of commentary instructions. All nine additional paths accounted for under the inspected archive contract. NES profile validated. No archive, publication or cleanup performed. Free space 24 GiB, scratch 11 MiB.

## Round 3 — pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch-only exception for the five residual bytes. [Preflight and annotation](d3/annotate.py) matched the pass-002 hash, ROM identity and exact physical complement below the ten-byte limit. Each entry below covers one byte including the header in file coordinates.

|File offset|Decimal|8 KiB PRG bank|Manual ID|
|---|---:|---:|---:|
|$02DB7|11703|1|144|
|$16916|92438|11|145|
|$175F8|95736|11|146|
|$1E156|123222|15|147|
|$1E5D1|124369|15|148|

All five received unlabeled generic Data via map.annotate with Manual provenance and zero confidence. Their meaning remains unknown. The [boundary review](redirect/r02-boundaries/result.md) could not distinguish a separate return from an interstitial byte. [R01-02 through R01-06](leads.json) remain unresolved as evidence questions. No new research, execution or reachability claim. The count includes 262,155 evidence-backed bytes plus five manual assignments.

All 143 earlier entries compare unchanged. The header has 16 classified and zero unknown bytes. PRG banks 0–15 and CHR banks 0–15 each have 8,192 classified and zero unknown bytes. Relative to pass-002, PRG 1 gained one Data byte and PRG 11 and 15 gained two each. Totals are 29,723 Code and 232,437 non-code, comprising 95,633 Data, 131,072 Image, 5,717 Padding and 15 Text.

Validation, save, export and [checkpoint verification](pass-003-verification.json) passed. The [source](../generated/pass-003/game.asm) rebuilt byte-identically. State, current export and [checkpoint map](../maps/pass-003.json) share SHA-256 90c4d16766de2db5c3699d5308f3a0bb6a8d4f94300456602b035a2ceab5bd19. Next phase should reconcile commentary with these five manual entries and preserve the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 terminal handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the explicit batch exception. Evidence supports 262,155 bytes. The other five are [Manual Data with unknown original roles](manual-fallback.md). Their zero confidence records the lack of structural proof. The earlier pass-002 terminal assessment remains the evidence judgment. Execution coverage remains 8,742 distinct sampled instruction bytes, including edited scenarios.

The [commentary phase](../commentary/progress.md) took pass-003 as input and left that checkpoint unchanged. It preserved [round 2](round-2/commentary/progress.md), reconciled the five new entries and verified all current source. The separate redirect closure reused the [rejection review](redirect/r02-boundaries/result.md). No new leads consumed or produced. R01-01 remains accepted and R01-02 through R01-06 remain unresolved in the [lead history](leads.json). No other actionable lead, pending research or blocker remains.

The [final review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 148 regions and 585 units. The [checkpoint](pass-003-verification.json) and [commentary rebuild](../commentary/verification.json) were byte-identical to the unchanged input. Verified the [reading copy](../commentary/reading-after.asm) against source SHA-256 701bc0240431ef26db45c1b68f44443bf563e5e54ec01c672cce5520148d6db6. Both map validators passed and the live and frozen files match pass-003.

[Archive options](../archive-options.json) account for all additional Markdown under the toolkit selection contract. Ten retained documents include the fallback record and prior conclusions. Six omitted documents are duplicate instructions. The NES profile passed validation and the published title and US release year match the [gameplay references](gameplay.md). Free space 24 GiB, scratch 11 MiB. No toolkit issues found. See the [report](toolkit-issues.md). No archive, cleanup or publication performed.
