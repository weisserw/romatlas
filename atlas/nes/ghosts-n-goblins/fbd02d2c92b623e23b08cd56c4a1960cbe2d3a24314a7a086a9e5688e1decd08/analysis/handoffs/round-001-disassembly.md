# Round 001 disassembly handoff

One disassembly pass finished. ROM incomplete.

ROM classification: 18.92% (24796 / 131088 bytes classified; 106292 bytes unknown).

8019 Code bytes +16777 Data bytes, 521 regions. All code annotations conservatively Static; accepted bank-aware graph incorporates runtime context/successor evidence but the NES candidate API itself reports Static/execution_coverage=false. No annotation falsely asserts Observed. Separate actual execution counts: old saved aggregate3328 physical starts, fresh loading/mechanics session2208; these overlap and must not be summed. Both saved summaries aggregate_dropped0, detail capacity0 intentionally discarded detailed events.

Per-bank code/data/classified/unknown counts and exact gaps: [progress](../progress.md), [counts](../round-001/classification-counts.json), [unknown intervals](../round-001/unknown-ranges.json). Header16 separately counted.

Validated internal state [state.json](../state.json); portable [current map](../../maps/current.json). Fresh checkpoint [pass-001 map](../../maps/pass-001.json), generated/pass-001, [verification](../pass-001-verification.json): byte-identical. Map hash a2ed4674b7f73b6cc3be75f49928de7eef6b0ae800789b69323160a465091b4a. Input hash unchanged fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08. Raw baseline also verified independently and never imported as classification.

Evidence/decisions: reset/IRQ=$C008, NMI=$C0F0, effective initial banks[0,1,14,15]. Bounded discovery batches startup, gameplay and loading-final retain candidates/references/diagnostics. Uniform-inspection.json retains exact run/change boundaries and neighbors for72 generic non-code runs; semantics intentionally unresolved. Header/vector words separately supported. No raw-export fallback counted.

Game: Ghosts 'n Goblins, exact region/revision unconfirmed. [Gameplay sources](../gameplay.md), [replay/checklist](../scenarios.json). Natural title; artificial RAM-assisted active graveyard, stone platform, blue cavern, ladder areas AC11/12 and throne-room final boss AC13. Selected snapshots local. Explicit correction: STAGE text screens are selector UI; additional Start needed for play. Imported snapshots adopt state directly. Exact buttons arrays, releases, budgets and patches recorded. A7=15 and AC selector tested; A6 intro-skip not independently isolated. Final BF=1 completion test did not reach ending after20 traced+180 untraced frames; no ending/credits claim. Supplemental bridge interrupted stage11 mechanics; stage12 resumed from durable selector, loading40 and active up/B15 traced. No evidence lost from saved classification.

Next focused investigation [leads](../leads.json): R1-STAGE-MENU verified. R1-DISPATCH unresolved indirects file$11CFA/$1D608: inspect pointer/selector contracts, then connected supported paths. R1-DATA-CONSUMERS: early-bank patterned data, inspect loading consumers and independent endpoints; classify supported generic data without requiring semantics. R1-ENDING: BF-only rejected in this scenario; check RAM81 gating near file$1D404 and final-boss/second-loop contract before a different shortcut. Decode artifact prefix starts mid-instruction and is not a routine-root proof. Do not repeat BF-only unchanged.

This is easy-gain phase handoff, not terminal exhaustion. Remaining mixed regions need redirect consumer/dispatch research; readable full-source commentary remains separate. No archival/publication/cleanup/toolkit changes performed.

Toolkit [issues](../toolkit-issues.md): one confirmed bug NES-001, generic documented button/pressed input silently ignored by NES; use full buttons array. No blockers, suspected issues or missing-feature entries. Toolkit source commit1252e91f830837ec151d8443ff9846338024e19f; configured release binary used throughout. Bridge interruption cause unestablished, not attributed to toolkit.
