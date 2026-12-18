# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly underway

Input is initialized workspace 48acd170…2fb7, no baseline or prior leads. Worker disassembly_1 starts from inspection.

## Round 1 · pass-001 disassembly complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal [state](state.json) contains 141 contiguous, evidence-bearing Static regions including 14,212 code bytes and 247,948 other bytes. Empty complement verified by sorted interval adjacency including header. Data includes Image and Padding. Bank rows use physical 8 KiB units. Execution remains partial. The saved [root union](d1/fetches.json) contains 3896 unique physical instruction starts including 2586 from unedited sessions. The ordinary first run has its own summary and no retained root list. No extrapolation to full execution. Full commentary and editorial review remain separate.

| Physical bank | Code | Data incl. images and padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 7701 | 491 | 0 |
| PRG 01 | 3929 | 4263 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1400 | 6792 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 45 | 8147 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 45 | 8147 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 45 | 8147 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 45 | 8147 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 45 | 8147 | 0 |
| PRG 14 | 659 | 7533 | 0 |
| PRG 15 | 298 | 7894 | 0 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both confirmed byte identity for 48acd170…2fb7. Internal map.validate, save/export and external validation passed. [Map](../maps/pass-001.json) SHA-256 e4d0366a28e6e9c8e6e208f8163c1373a680f95fc0f6eed3915b3b7cf0fc1bd1. [Source](../generated/pass-001/game.asm) rebuilt with configured release. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No incoming IDs in [leads](leads.json). [Routes](scenarios.json) cover all five event types, final trail selection, failure and trophy. See [gameplay](gameplay.md), [control walk](d1/all.json), [data references](d1/allrefs.json) and [annotation rationale](d1/classify.py). All retained contextual roots match code at the resolved physical offset. Alternate entry points and static-only paths are documented in [investigation](investigation.md). Next step is source commentary, including audio overlaps and static-only entries. No residual structural intervals.

## Round 1 · commentary underway

Input pass-001 (e4d0366a…1bd1), no lead IDs. Coordinator checked all 141 physical regions for contiguous coverage. Editorial review pending.

## Round 1 · commentary complete

Input and output structural checkpoint pass-001, map unchanged. [Commentary handoff](../commentary/progress.md) covers 141 reviewed regions, 438 units and all 262,160 bytes. Fresh [verification](../commentary/verification.json) confirmed byte identity. [Reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed or produced. The 42-section course arrays and paired obstacle frames are documented in source. [Limitations](../commentary/uncertainties.md) include two sound countdown reads that alias following instructions, with primary code identity retained. No deferred current-source ranges. Redirect and final acceptance remain separate.

[Commentary handoff](../commentary/progress.md) from commentary_1, pass-001 unchanged, verified source 7f5a5661…6c4c, 141 regions and 438 units reviewed. No lead IDs consumed or produced. No toolkit issues found.

## Round 1 · redirect underway

Input pass-001 and matching frozen commentary, no incoming leads. Examine [uncertainties](../commentary/uncertainties.md), evidence, structure and bank contexts before acceptance.

## Round 1 · redirect complete

Pass-001 in and out, no IDs consumed, added or updated in [leads](leads.json). [Independent check](redirect/r1-audio-graphics/results.txt) reconciled all 14,212 code bytes, three dispatch tables, retained fetches and 141 adjacent regions. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Zero classification changes proposed. [Handoff](redirect/r1-audio-graphics/handoff.md) documents the eight song spans, overlapping envelope and rate boundaries, 118 rider records, static-only entries and progression review. [Verified source](../commentary/verification.json) unchanged. Final editorial checks should apply those table clarifications before acceptance and fresh verification.

## Round 1 · final editorial acceptance complete

Pass-001 unchanged, no lead IDs. Applied the [redirect handoff](redirect/r1-audio-graphics/handoff.md) and reviewed the shared data extents. [Final commentary audit](../commentary/audit.json) passed for 141 regions and 475 units, including a fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). [Acceptance notes](../commentary/progress.md) and [remaining semantic limitations](../commentary/uncertainties.md). Source e57e005e…f5df. No deferred editorial work.

## Round 1 · terminal handoff, whole ROM classified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-001 remains the final structural checkpoint, with no outstanding [leads](leads.json) or pending units. The [redirect review](redirect/r1-audio-graphics/handoff.md) resolved shared audio and rider records within the existing data map. The [final commentary](../commentary/progress.md) incorporates these findings. [Audit](../commentary/audit.json) covered 141 regions and 475 units. [Verified source](../commentary/source/game.asm) e57e005e…f5df rebuilt byte-identically. The [reading copy](../commentary/reading-after.asm) reflects this source. Store and portable map validation and redirect reconciliation passed again. The [portable NES map](../maps/current.json) is the ROM-free sharing artifact. Keep internal evidence and source local.

Execution coverage is partial. The trophy used an artificial transition. Independent callers for four static helpers, artistic interpretations and some dual-use sound bytes remain uncertain as detailed in [limitations](../commentary/uncertainties.md). No toolkit issues found ([report](toolkit-issues.md)). No archive, cleanup or publication performed. [Options](../archive-options.json) retain the redirect plan and findings alongside default records. No unrecognized scratch Markdown remained.
