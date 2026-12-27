# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized input, no checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 16430, non-code 245730 including 122880 Image. All 657 regions have evidence. 4366 observed ROM opcodes spanning 8987 bytes including RAM-edited scenarios. Natural subset 3192 opcodes spanning 6572 bytes. No execution claim for remaining static code.

|8 KiB physical PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|2864|5328|0|
|1|1505|6687|0|
|2|199|7993|0|
|3|1017|7175|0|
|4|385|7807|0|
|5|26|8166|0|
|6|222|7970|0|
|7|26|8166|0|
|8|222|7970|0|
|9|26|8166|0|
|10|329|7863|0|
|11|164|8028|0|
|12|167|8025|0|
|13|26|8166|0|
|14|7414|778|0|
|15|1838|6354|0|
|CHR 0–15 each|0|8192|0|
|Header|0|16|0|

No incoming leads. Internal validation passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically against workspace SHA-256. [Verified map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm), [state](state.json), [routes](scenarios.json), [evidence](d1/notes.md). Structural pass complete pending independent review. Full commentary and editorial verification outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


## Round 1 — commentary active
Input pass-001, map a02660cf7a67. No incoming lead IDs. Coordinator verified contiguous classified coverage and reported the percentage.

## Round 1 — commentary complete

Pass-001 unchanged. [Handoff](c1/notes.md) covers all 657 regions and 904 units, including the packed CHR map checks. [Verification](../commentary/verification.json) passed byte-identically and the [reading copy](../commentary/reading-after.asm) is current. No pending commentary ranges, structural contradictions or new execution claims. Editorial audit remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect active
Input pass-001 and c1/notes.md. No outstanding IDs. Check structural assumptions and milestone evidence.

## Round 1 — redirect r1 complete, final editorial acceptance active

[Plan](redirect/r1/plan.md) and [handoff](redirect/r1/notes.md) checked indirect control flow and extended the scene 5/3 and inventory experiments. [Results](redirect/r1/results.txt) found no conflicting opcode starts. The additional 191 starts (391 bytes) are artificial observations of existing Code. Pass-001 unchanged, verified map a02660cf7a67, zero unknowns. No lead IDs consumed, produced or ready in [ledger](leads.json). Shop evidence goes to final editorial review. No toolkit issues found.

## Round 1 — final editorial acceptance complete

[Findings](../commentary/editorial-audit.md) include verified shop slots, item costs, corrected scene names and exit switch lengths. All 657 regions and 911 units reviewed. [Final audit](../commentary/audit.json) passed with fresh byte-identical verification and [reading copy](../commentary/reading-after.asm). Structural pass-001 unchanged, no deferred editorial ranges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — terminal handoff, whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Coordinator checked continuity, evidence and review coverage, verified the frozen and current pass-001 hashes, validated the store and portable map, and matched the reading copy and final source to the successful audit. Use [editorial findings](../commentary/editorial-audit.md) for corrected shop switch counts and title/menu identities. The packed CHR stream analysis in [c1](c1/notes.md) supersedes the initial uncertainty about page one. No pending leads or editorial work. [Scenarios](scenarios.json) include artificial progression, without proof of continuous play or boss defeat. [Archive options](../archive-options.json) retain all four additional Markdown documents. No archive, cleanup or publication performed. No toolkit issues found.
