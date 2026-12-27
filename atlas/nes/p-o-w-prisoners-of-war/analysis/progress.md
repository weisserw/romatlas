# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input initialized workspace cf97684a, no prior checkpoint or leads. Worker d1 starts inspect and baseline.

## D1 • structural pass finished, editorial review pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Investigation](investigation.md) covers static evidence, first-pass dispatch and boundary corrections. No incoming leads. [Gameplay](gameplay.md) and [scenarios](scenarios.json) document title and combat, five artificial stage loads, two encounter probes and the helicopter ending. One encounter had corrupted graphics. No natural later-stage access claimed. [Routes](routes1.log) and [encounters](boss1.log) sampled trace windows only. Capacity zero intentionally drops all detail. Aggregate drops zero. No budget stop in retained runs. Initial default timeout on long boot avoided by explicit per-step bounds. d1boss0 includes boot samples too. Aggregate physical instruction gains in replay order were 1754 startup and intro, 1212 distinct during combat window with some shared, and 4223 total distinct across all routes. Actual execution outside samples unmeasured. Fixed code views leave unrelated lower banks unresolved. No unsupported dead code claims.

Baseline, pass-001 and corrected [pass-001b](pass-001b-verification.json) validated and rebuilt byte-identically. Pass-001 had 31294 code and 230866 data. Split four more selector bytes after checking exact mask count and branch landing. Current [state](state.json), [map](../maps/current.json) and [assembly](../generated/pass-001b/game.asm) match pass-001b. No remaining unknown ranges. Whole task incomplete until full current-source commentary and editorial checks. Review handler names, branch purposes, indexed RAM and mixed packed data boundaries. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical range | Code | Data incl image and text | Unknown | Observed code subset |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 1615 | 6577 | 0 | 1432 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 549 | 7643 | 0 | 518 |
| PRG 3 | 1711 | 6481 | 0 | 288 |
| PRG 4 | 2428 | 5764 | 0 | 394 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 2560 | 5632 | 0 | 452 |
| PRG 9 | 2462 | 5730 | 0 | 150 |
| PRG 10 | 3424 | 4768 | 0 | 593 |
| PRG 11 | 1738 | 6454 | 0 | 326 |
| PRG 12 | 2489 | 5703 | 0 | 498 |
| PRG 13 | 1391 | 6801 | 0 | 388 |
| PRG 14 | 7750 | 442 | 0 | 3285 |
| PRG 15 | 3181 | 5011 | 0 | 548 |
| Each CHR bank 0–15 | 0 | 8192 | 0 | 0 |
| Total | 31298 | 230862 | 0 | 8872 |

All 791 regions carry structural evidence. 21 initial labels. Editorial review pending.

New physical instruction starts in scenarios.json order were 1754, 608, 561, 0, 0, 43, 0, 414, 542, 301, 0. Mission complete added visual confirmation after the earlier ending sample.

## Round 1 · Commentary active

Input pass-001b, no lead IDs produced by disassembly. Review all 791 regions.

## Round 1 · Commentary handoff C1

Pass-001b unchanged. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Maintained source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [scope](../commentary/progress.md) and [fresh audit](c1-audit.json) complete. Editorial audit and byte comparison passed on all 791 regions and 1,269 reviewed unit records. Inline dispatch consumes JSR returns, encounter selectors choose both PRG pair and word, and the boss damage path discards interrupted actions. No pending editorial ranges or changes to maps. No lead IDs consumed or produced. [Open interpretations](../commentary/uncertainties.md) include mixed stream subdivisions, natural selector access and setup for the corrupted encounter, with a bounded comparison for redirect. No toolkit issues found in C1. [Report](toolkit-issues.md).

## Round 1 · Redirect active

Input pass-001b and C1 c455372e, no unknown complement or incoming lead IDs. Check concrete uncertainties and boundary evidence.

## Round 1 · Redirect handoff R1

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-001b C1 unchanged, 31298 code, 230862 other. [Checks, assisted approach and limits](redirect/r1/review.md) and [scenarios](scenarios.json). No lead IDs consumed, added or ready. No proposed or accepted changes. Recovery of the map approach improved the helicopter fight, with residual edge artifacts. [Verification](pass-001b-verification.json) and [editorial audit](c1-audit.json) remain applicable. No toolkit issues found ([report](toolkit-issues.md)). Return for coordinator review.

## Round 1 · Final editorial acceptance after R1

Pass-001b unchanged. [C1 final](../commentary/progress.md) incorporated R1 in 19 source notes, matched review summaries and corrected bank-heading line drift in inventory links. [Fresh audit](c1-final-audit.json) verified byte identity, 791 regions and 1,269 review records. [Reading copy](../commentary/reading-after.asm) refreshed. No pending editorial ranges or lead IDs consumed or produced. [Remaining limits](../commentary/uncertainties.md) record the assisted fight artifacts, static callers and packed stream details. No toolkit issues found in final review.

## Terminal handoff · Round 1 accepted

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification complete at pass-001b. The coordinator checked the contiguous internal partition, nonempty evidence, observed and static counts, boundary investigation and R1 review. 22,426 static and 8,872 observed code bytes, 98,126 data, 1,664 text and 131,072 image bytes. Observed counts describe the checkpoint's samples, including assisted routes. Store and portable map validation both returned ok. Current map matches the checkpoint and C1 baseline, state matches the frozen store. No lead IDs remain in [the ledger](leads.json). [R1](redirect/r1/review.md) resolved the setup comparison and data extents without a structural change.

Final commentary dfa45736 passed independent rerun of [audit](../commentary/audit.json) with byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). Reviewed 791 regions and 1,269 unit records. Checked naming and explanations in sound, actor bounds, player recovery and data. [Limits](../commentary/uncertainties.md) include unconfirmed natural entries and assisted graphics artifacts. No full playthrough or compatibility claim. No toolkit issues found ([report](toolkit-issues.md)). [Document selection](../archive-options.json) preserves both additional R1 documents. No unrecognized scratch Markdown. No archive or publication performed.
