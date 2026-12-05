# Commentary round 1 handoff

Current-source commentary complete; ROM classification incomplete: 24,419 / 24,592 (99.30%), 173 unknown. No structural/ROM/toolkit changes. maps/round1-disassembly.json, maps/current.json and analysis/state.json unchanged; map/state SHA-256 7a277522fe4b61b410ee29154e2b78291882e4dc3329b00e6aef4fe1c17f1f1f.

Maintained commentary/source/game.asm and refreshed reading-after.asm explain all classified code/data/CHR and unknown boundaries. All 18 scaffold entries reviewed; 360 purpose/algorithm unit summaries, 1,034 control labels, 519 symbols/constants. No unread range or naming/comment backlog. Exact emitted source count is 6,587 instructions / 13,413 bytes, distinct from prior discovery-graph count. Scope/examples: analysis/commentary-round1/readability-assessment.md and scope-assessment.json. Final editorial audit pending, not run.

Fresh commentary/verification.json passes byte-identical. Source SHA-256 c2c596734ca3dc82b8d2b709efebf6503f0e2448780c61ec18d54e7efdccd725. Input identity unchanged. Frozen before/, manifest/baseline and source/assets retained locally. No publishing/archive/cleanup.

Redirect questions (supporting source contracts in commentary/uncertainties.md):

1. Derive finite deferred-command selector domain from enqueue callers and CPU $F135 dispatcher. High nibble indexes words from $BFFE (zero aliases IRQ vector; nonzero enters $C000 tables), payload goes to scratch zero/low-nibble parameter to scratch one, synthetic return to $F135 precedes indirect jump. This gives a static/stack-contract route to R1-L01 physical [$3426,$349D) and R1-L02 [$34B3,$34E2); natural selection is not required for static role proof.
2. R1-L03 physical [$0696,$0699) and [$16D8,$16DC) remain adjacent alternative-entry/shared-tail questions; neighboring movement/composite mechanics now named.
3. Exercise: distinguish $041F frame enable, $4A mode, $EA type, $EC phase and $0402 problem count. BeginNextExerciseProblem $E7FC handles phase five → operand generation/computation/reset → phase one expected-answer collection. SelectExerciseTypeFromPlayer $E32D derives type from sprite pose/Y and restores type score. Follow natural selector writers and this initialization graph for R1-G01; count changes alone are insufficient. Result path $E9C0/$CB44 supports ten-question transition.
4. B action $E674 rebuilds operand/answer display and sets phase $16 with player/source pose reset; visible question-mark give-up identity remains tentative. Some replay/result flag meanings, audio-event associations and data subobjects remain uncertain but mechanically explained.

Toolkit: existing confirmed NES-001 only, zero suspected/missing-feature additions, no blocker. No new commentary toolkit issue; analysis/toolkit-issues.md retained. No runtime gameplay research in this phase. About 29 GiB free; prior evidence retained.
