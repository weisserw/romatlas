# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized input, no prior checkpoint or incoming leads. Run inspect and baseline once.

## Round 1 disassembly handoff / pass-001

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

Incomplete. 988 regions with evidence, 23329 code (8074 Observed, 15255 Static), 369902 non-code. Only unknown is physical 0x1C48A, an isolated possible return preceding the stage layout table. [Investigation and redirect question](investigation.md). No incoming leads. Baseline verified once. map.validate, save, export and [pass-001 verification](pass-001-verification.json) succeeded byte-identically. [Frozen map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). Full commentary pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [research](gameplay.md) cover ordinary startup, street combat, all stage indices by artificial branching, final encounter and victory. 3686 unique sampled instruction starts, 1792 natural. Timed-out exploratory 160-frame continuous trace discarded. Subsequent sampled Instruction traces used capacity zero, dropping details by design, zero aggregate drops. Each route JSON under traces retains contextual roots and summary. No gain in unique starts from the direct stage 16 shortcut after prior scenes. See class1.py for static traversal and record1.py for counts.
Header (16 bytes) and each CHR bank 0–31 (8192 bytes each) are fully classified as non-code.

|PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|1745|6447|0|
|2|216|7976|0|
|3|2271|5921|0|
|4|0|8192|0|
|5|1509|6683|0|
|6|0|8192|0|
|7|976|7216|0|
|8|546|7646|0|
|9|836|7356|0|
|10|0|8192|0|
|11|1215|6977|0|
|12|2424|5768|0|
|13|3369|4823|0|
|14|6874|1317|1|
|15|1348|6844|0|

## Round 1 — commentary active

Input pass-001, no lead IDs. Preserve physical 0x1C48A for redirect.

## Round 1 commentary handoff / pass-001

[Commentary progress](../commentary/progress.md), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json), [verification](../commentary/verification.json). All 989 entries reviewed including the explained gap. The 23,329 code and 369,902 non-code bytes have current-source readability coverage. Final source rebuilt byte-identically and the reading copy was refreshed. Editorial audit remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Redirect has one residual byte, physical [0x1C48A,0x1C48B), fixed bank 14 CPU $C47A. [Question and unresolved meanings](../commentary/uncertainties.md). No classification changes or incoming lead IDs.

## Round 1 — redirect active

Input pass-001 and verified commentary, no incoming lead IDs. Review the single physical gap and commentary questions.

## Round 1 redirect handoff / pass-001 unchanged

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

Incomplete. [Review](redirect/r1-palette/review.md), [tests](redirect/r1-palette/results.txt), [leads](leads.json). No IDs consumed, produced or updated. Zero proposed or accepted bytes. Expanded literal checks to compare selector contracts, split transfers, return encodings, aliases and indexed bounds. All other 15 mapped jumps followed by $60 have separate branch entries. No analogous entry, epilogue or non-code pattern settles physical 0x1C48A. Resolved preset meter RAM and offset arithmetic questions in the research notes. No further actionable test identified. Coordinator rejection review pending.

Unchanged [checkpoint](pass-001-verification.json) and [commentary](../commentary/verification.json) both verified byte-identically, final editorial audit pending. [Scenarios](scenarios.json) include victory. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Final editorial acceptance / pass-001

[Editorial review](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) passed with 989 regions and 1,137 unit records. Rebuild byte-identical, reading copy refreshed, structural maps unchanged. The corrected victory lookup selects song 0 through card ID 7. One physical byte at 0x1C48A remains unclassified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 terminal handoff — justified incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

[Coordinator assessment](terminal-review.md) accepts the [rejection review](redirect/r1-palette/review.md) with the documented card lookup correction. Fixed PRG 14 $C47A, physical 0x1C48A, remains ambiguous between a return and data. [Lead history](leads.json) has no ready, consumed or produced IDs. No further discriminating test identified. This ends orchestration with incomplete classification.

Final checkpoint [pass-001](pass-001-verification.json) matches both validated maps and the frozen commentary inputs. Both generated and [commented source](../commentary/source/game.asm) rebuilds match the original image. [Audit](../commentary/audit.json) passed and [reading copy](../commentary/reading-after.asm) matches current source. [Archive options](../archive-options.json) account for all 13 Markdown paths under analysis and commentary, with three additional documents selected and no disposable Markdown. No archive or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly handoff / pass-002

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Complete under the explicit user batch exception. The saved internal map matched pass-001 and its entire physical complement was [[115850,1]], [115850,115851) or [0x1C48A,0x1C48B). Only that byte, fixed PRG 14 CPU $C47A, was added via map.annotate as unlabeled generic Data, Manual ID 989, confidence 0.5. Meaning unknown. The [prior review](redirect/r1-palette/review.md) could not distinguish a possible RTS from data. The exception supplies authorization only, with no new structural or reachability evidence. All 988 prior regions unchanged. No new research, gameplay, or [lead](leads.json) activity.

23,329 code and 369,903 non-code. Header 16/16 and each CHR bank 0–31 8192/8192 classified as non-code. PRG counts from saved state follow.

|PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|1745|6447|0|
|2|216|7976|0|
|3|2271|5921|0|
|4|0|8192|0|
|5|1509|6683|0|
|6|0|8192|0|
|7|976|7216|0|
|8|546|7646|0|
|9|836|7356|0|
|10|0|8192|0|
|11|1215|6977|0|
|12|2424|5768|0|
|13|3369|4823|0|
|14|6874|1318|0|
|15|1348|6844|0|

map.validate, save and export succeeded. Internal state and current map match [pass-002](../maps/pass-002.json). [Checkpoint verification](pass-002-verification.json) confirmed a byte-identical [rebuild](../generated/pass-002/game.asm) and unchanged input hash. Next phase should refresh commentary and audit against pass-002 while preserving the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary and final editorial acceptance / pass-002

Preserved [round 1](round-1/commentary/progress.md) and prepared a fresh baseline matching pass-002. [Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for all 989 regions and 1,137 units. The [rebuild](../commentary/verification.json) matched the original and the [reading copy](../commentary/reading-after.asm) was refreshed. [Region 989](../commentary/source/game.asm#L9864) remains generic Data solely by user exception. Its meaning and possible RTS are unresolved. No deferred source ranges, new leads or [toolkit issues](toolkit-issues.md).

## Round 2 redirect closure / pass-002

Verified [pass-002](../maps/pass-002.json) covers 393232/393232 bytes with no gaps or overlaps. Unknown complement `[]`. The [prior terminal review](terminal-review.md) still applies. The selector needs no extra return and the adjacent arrays do not extend backward. Only the explicit user exception assigns Manual Data to `[[115850,1]]` at fixed PRG 14 $C47A. A possible RTS remains unresolved. No new evidence or discriminating test emerged from commentary. No research reopened, no actionable [leads](leads.json), and no further round proposed.

## Round 2 terminal handoff — pass-002

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Final decision](terminal-review.md) under the explicit user exception for `[[115850,1]]` only. 393,231 bytes retain structural evidence. One Manual Data byte remains ambiguous between data and a possible RTS. No change in execution coverage. No lead IDs consumed, updated or produced. No further investigation requested.

The validated [map](../maps/current.json), internal state, commentary baseline and [checkpoint](pass-002-verification.json) agree. Generated and [commented source](../commentary/source/game.asm) rebuilt byte-identically. [Audit](../commentary/audit.json) passed for 989 regions and 1,137 units. [Reading copy](../commentary/reading-after.asm) current. [Archive options](../archive-options.json) account for 19 Markdown files, selecting six additional documents and omitting three duplicate instruction files. No archive, deletion or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
