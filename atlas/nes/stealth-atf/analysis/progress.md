# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized state, no checkpoint or leads. Baseline pending. See analysis/scenarios.json for progression.

## Pass 001 verified result

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically with the configured binary. map.validate, map.save, map.export succeeded. [Internal map](state.json), [current export](../maps/current.json) and [checkpoint map](../maps/pass-001.json) agree. Map SHA-256 296eac882b78bf84af82feb051d3516a74eacab15789b02aa1dcc8add8fcc415. [Independent count check](p1/check.py) found 739 evidence-bearing regions, no gaps or overlaps, and matched 4711 accepted physical instruction starts to map views. Code 34341 bytes (11003 Observed, 23338 Static), non-code 227819 (108359 Data, 676 Text, 118784 Image). The 16-byte header is all classified Data. Every 4 KiB CHR page 0–31 has 4096 classified and 0 unknown. PRG counts use physical 8 KiB indices.

| PRG | Classified | Code | Data including text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 8192 | 2391 | 5801 | 0 |
| 1 | 8192 | 6613 | 1579 | 0 |
| 2 | 8192 | 5499 | 2693 | 0 |
| 3 | 8192 | 0 | 8192 | 0 |
| 4 | 8192 | 1425 | 6767 | 0 |
| 5 | 8192 | 0 | 8192 | 0 |
| 6 | 8192 | 1528 | 6664 | 0 |
| 7 | 8192 | 4410 | 3782 | 0 |
| 8 | 8192 | 52 | 8140 | 0 |
| 9 | 8192 | 0 | 8192 | 0 |
| 10 | 8192 | 1425 | 6767 | 0 |
| 11 | 8192 | 0 | 8192 | 0 |
| 12 | 8192 | 5499 | 2693 | 0 |
| 13 | 8192 | 0 | 8192 | 0 |
| 14 | 8192 | 5499 | 2693 | 0 |
| 15 | 8192 | 0 | 8192 | 0 |

No incoming lead IDs or failed leads. Empty initial state expanded using [static and observed evidence](investigation.md), [scenarios](scenarios.json) and retained symbols. Confirmed normal menu, runway, cockpit, weapons and pause. RAM-assisted probes reached bonus, landing, game over, mission 8 and mission 9 wrap. No separate boss or victory transition found. Code copies have structural views only. No open classification ranges. Next phase is commentary and independent review of [source](../generated/pass-001/game.asm) using [handoff](p1/handoff.md). Full editorial completion remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active
Input pass-001, no lead IDs. Classification percentage reported.

## Round 1 commentary handoff on pass-001

[Handoff](editor/handoff.md) and [reading checks](../commentary/progress.md). All 739 intervals reviewed, 467 units split into 863 records. No deferred ranges. ROM classification remains 100.00% (262160 / 262160 bytes classified, 0 unknown). State and map unchanged. No incoming or outgoing lead IDs. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Editorial acceptance pending with coordinator. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Coordinator accepted the commentary handoff on pass-001. Checked the reading copy at Terrain_HighDirectory through Terrain_HighDone, Menu_ReadReportToken, Menu_CheckTouchdownEnvelope and Fixed_TickEffect through Fixed_HandlerWords. Directory indexing, signed clipping and reversed strides, paced row packets, touchdown limits and the unchecked extension selector are explained beside the operations. Source hash agrees with verification.

## Round 1 — redirect active

Input pass-001 and [commentary handoff](editor/handoff.md). No lead IDs or unknown complement. Check structural evidence independently before editorial acceptance.

## Round 1 redirect handoff

[Review](redirect/r1/handoff.md) on pass-001 with no incoming or outgoing IDs. Independent width/view checks and stream parsing resolved apparent data targets. ROM classification remains 100.00% (262160 / 262160 bytes classified, 0 unknown). No edits to verified state, source or checkpoint. Coordinator editorial audit and verification outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — terminal handoff, whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json). [Disassembly](p1/handoff.md), [commentary](editor/handoff.md) and [redirect](redirect/r1/handoff.md) finished sequentially. No lead IDs consumed, generated or outstanding in [leads](leads.json). The independent width and bank check reproduced its recorded output. The region and observation check confirmed 34341 code bytes, 227819 non-code bytes and 4711 observed instruction starts. Only 11003 code bytes have observed execution. See [scenarios](scenarios.json) for assisted visits and [limitations](../commentary/uncertainties.md) for unresolved meanings.

Configured binary store and map validation both passed. [Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 739 regions and 863 unit records. The [source](../commentary/source/game.asm) rebuilt byte-identically and the [reading copy](../commentary/reading-after.asm) was refreshed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Document selection](../archive-options.json) retains all additional phase handoffs and the redirect plan. No disposable Markdown identified. No archive or publication performed.
