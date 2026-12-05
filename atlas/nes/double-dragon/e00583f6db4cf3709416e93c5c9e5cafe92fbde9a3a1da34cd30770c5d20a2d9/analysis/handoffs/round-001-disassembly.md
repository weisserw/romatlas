# Round 001 disassembly handoff

Status: single pass complete; ROM incomplete. Next: full current-source commentary, then connected redirect research.

ROM classification: 59.02% (154714 / 262160 bytes classified; 107446 bytes unknown).

Formula: 100 × C/T; C=154714 unique evidence-backed physical bytes, T=262160 entire file, U=107446. Unknown gaps and raw emission excluded. Code19869/Data3773/Image131072. Per-bank counts and exact residuals: [accounting](../round-001/accounting.json), [unknown complement](../round-001/unknown.json), [progress](../progress.md). Execution separately: 7862 physical opcode starts, 15984 fetched instruction bytes (6.10% whole ROM); includes artificial scenarios. All classified bytes have evidence metadata; semantic/readability audit pending.

Checkpoint: [map](../../maps/round-001-disassembly-final.json), [verification](../round-001-disassembly-final-verification.json), source generated/round-001-disassembly-final. Internal validate + source rebuild passed byte identical; ROM SHA unchanged. Map SHA f37b35f127ec6cfcd15a77ff92fdd6e00b1f2b0be2c148459c12e7b0a5fb5842. Current state analysis/state.json; no live process needed.

Findings: Double Dragon NES; MMC1 effective 8 KiB views preserved. Header/CHR/vector structure; 19869 supported code bytes from fetched roots and static call/branch closure; maximal uniform non-code runs and seven bounded selector/menu/save tables. Static reachability and natural gameplay remain separate.

Gameplay: [scenarios](../scenarios.json) includes exact press/release/budgets/patches, snapshots and captures. City combat, industrial, forest, hideout, final arena/rescue room and Mode B duel verified visually. Initial cold title parks; warm signature routes $E21A. Artificial PC=$E21A/stack=$FF initializes real menu. Stage initializer $E45F restores progression from $06AB, so patching $003D alone failed; corrected saved-player patches visit later missions. Final boss and terminal ending remain unverified after bounded attempts. Mode B Select×2 -> Start -> A -> VS; supported delay-return bypass yielded active PLAYER1/CPU arena.

Evidence: [investigation](../investigation.md), round-001/direct.jsonl exact RPC replies, *-contexts.json bank-aware fetch roots, *-contracts.txt static contracts, static-analysis*.json connected batches, uniform-accepted.json generic-run bounds. Reconciliation recovered accepted annotations across saved batches with no partial conflicts; all raw evidence preserved.

Consumed leads: none initially. Verified startup/menu, stage-save and Mode B contracts; superseded wrong input schema and stage-only patch. Produced [leads](../leads.json):
- R1-STAGE-DATA: C991 (background pointers/bank), 9907/9924 (encounter hierarchy); combine independent stage/section/encounter domains with parser bounds to classify supported banked data slices.
- R1-FINAL-TRIGGER: inspect A424 dispatch and 0517/0518 event state using final arena/rescue snapshots; resolve spawn/ending prerequisites before more movement.
- R1-WARM-BOOT: FF80 signature $35/$AC->$53 and E1A1 menu branch; optional source-backed reset-entry test. Avoid repeated cold Start/delay experiments.

Deferral rationale: graph roots/calls/branches and cheap distinct gameplay paths taken; remaining parser bounds/indirect dispatch and ending-event contracts need redirect. No terminal exhaustion conclusion. Broad raw unknown banks have competing code/data interpretations, so not blanket classified; independently clear uniform runs already Data.

Toolkit: [issues](../toolkit-issues.md), NES-001 confirmed input documentation/validation defect; NES-002 missing RAM-preserving soft reset; no blockers. No toolkit/ROM changes, deletion, publishing or archive.
