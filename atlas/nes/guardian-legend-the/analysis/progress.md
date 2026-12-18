# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized workspace, no checkpoint or incoming leads. Output and verification pending.

## Round 1 disassembly result · pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The internal map has 1,234 evidence-bearing regions. 41,979 bytes decode as 18,946 instructions and 89,109 bytes have non-code roles including the header. Across 58 sampled trace windows, 4,147 distinct opcode starts cover 8,698 instruction bytes. Controller-only samples account for 3,071 starts and 6,441 bytes. The rest of the observed union required edited samples in this pass. These are sampled execution counts, independent of structural completeness.

|Physical 8 KiB bank|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES|0|16|16|0|
|0|3111|5081|8192|0|
|1|0|8192|8192|0|
|2|1039|7153|8192|0|
|3|0|8192|8192|0|
|4|2381|5811|8192|0|
|5|0|8192|8192|0|
|6|4948|3244|8192|0|
|7|0|8192|8192|0|
|8|19|8173|8192|0|
|9|0|8192|8192|0|
|10|2580|5612|8192|0|
|11|1491|6701|8192|0|
|12|7081|1111|8192|0|
|13|7384|808|8192|0|
|14|4629|3563|8192|0|
|15|7316|876|8192|0|

No incoming lead IDs. Local findings, dispatch checks and ambiguity review are recorded in [investigation](investigation.md). See [routes](scenarios.json), [gameplay](gameplay.md), [fetch aggregates](r1/fetches.json.gz), [predecessors](r1/graph.json.gz), [baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json). Internal map validated, saved and exported. The [checkpoint map](../maps/pass-001.json) generated [assembly](../generated/pass-001/game.asm) and rebuilt byte-identically against SHA-256 5dd3fc3140066c3574b69557d3ebfe08fb0d110eaf8e309634ab1398eb0857b7. The structural pass is complete pending independent review. Full commentary and editorial audit remain. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Primary evidence includes bank-aware vector discovery, sampled gameplay fetches, recovered inline PPU and bank-call contracts, the actor and sound dispatch tables, indexed parameter references and bounded pattern review. Normal play covered title, password UI, shooter and map. RAM-assisted paths reached the maze, Areas 5, 9, 21 and 22, final boss, score and staff. The first transition-mask attempt was superseded by a confirmed corrected route. No natural end-to-end win claimed. Next phase is full current-source commentary. Compressed snapshots and selected captures reside in [r1](r1/).

## Round 1 — commentary in progress

Input pass-001 verified. Disassembly consumed and produced no lead IDs. Full current-source review pending.

## Round 1 — commentary result • pass-001

Input and output classification checkpoint pass-001, unchanged. No leads consumed or issued. Full current-source review covers 1,234 scaffold regions and 1,885 unit records, with zero pending ranges. See [commentary handoff](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [definitions](../commentary/source/definitions.inc) and [reading copy](../commentary/reading-after.asm). [Fresh verification](c1/handoff-verification.json) passed byte-identically and [reading refresh](c1/handoff-reading.json) succeeded. Known limitations concern handler and graphic identities, shared stream boundaries and ordinary reachability of local helper contracts. No classification contradiction found. Ready for redirect. Final editorial audit is pending separately.

## Round 1 — redirect in progress

Input pass-001 and verified round 1 commentary. No incoming IDs. Structural complement empty, checking for contradictions and actionable leads.

## Round 1 — redirect result • pass-001

Unchanged verified pass-001. Exact complement [], 131,088 classified, zero proposed or newly accepted bytes. No incoming, added, updated or ready IDs. [Independent checks](redirect/r01/results.txt) reconcile all observed starts and constrain graphics and shape extents. [Handoff](redirect/r01/handoff.md) records exceptional selectors, the reversed offscreen flag comment and graphics label corrections for final editorial review. No new gameplay or observation claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial acceptance and verification remain.

## Round 1 — final editorial acceptance in progress

Input unchanged pass-001 and redirect r01. Resolve the documented commentary issues, refresh inventory and verify.

## Round 1 — terminal handoff • whole-ROM complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Input and output are [pass-001](pass-001-verification.json). No [lead IDs](leads.json) consumed, produced or pending. The 41,979 code and 89,109 non-code bytes partition the image exactly. All regions have evidence. The [independent redirect review](redirect/r01/handoff.md) found no structural contradiction. The configured release binary returned ok for both store and portable map validation. Current, checkpoint and frozen maps match SHA-256 68fd2784847a38d895c7e0fa3576c21f5d85a22182a0e65538a47549653f6233.

The [editorial review](../commentary/editorial-audit.md) incorporated all four redirect findings. The [audit](../commentary/audit.json) passed for all 1,234 regions and 1,990 units. The [verified source](../commentary/source/game.asm) rebuilt byte-identically, with source hashes checked against the final files and the [reading copy](../commentary/reading-after.asm) checked against the expanded source. No pending review. The [remaining uncertainties](../commentary/uncertainties.md) concern names, resource use and ordinary reachability. Sampled execution covered 8,698 instruction bytes, including 6,441 from controller-only play. Later progression including the final boss and credits used RAM edits. No natural victory or exhaustive execution claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the redirect plan and findings beyond the default documents. No unrecognized scratch Markdown remained. The NES profile uses the [verified US release year](gameplay.md). All work remains local. No archive, cleanup or publication performed.
