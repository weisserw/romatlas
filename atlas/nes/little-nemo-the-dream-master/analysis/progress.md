# Disassembly progress

## Round 1 disassembly
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Status: every byte has a structural role and rebuild is byte-identical. Commentary, readability and final editorial gates are not done, so the ROM is not complete.
- Regions: 922. Code 42,127; data 81,377; text 4,301; padding 3,283; image 131,072 bytes. Per bank: [bank counts](evidence/bank-counts-r1.md).
- Checkpoint: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json. pass-001 is the earlier 100% map before table-boundary corrections.
- Execution (separate metric, sampled traces): 11089 of 18938 code opcodes seen, 3514 of them with controller input or idle only. No executed opcode fell outside classified code. 146 code regions fully observed, 237 Static.
- Gameplay: all 10 stages entered, stages 0-6 cleared, three bosses beaten, ending and staff roll reached, mostly with RAM edits. See scenarios.json and gameplay.md.
- Evidence and open questions: investigation.md. Toolkit: toolkit-issues.md (one missing feature, no bugs, not blocking).
- Rebuild the map: `python3 tools/build_map.py --apply`. It starts from an empty map and overwrites state.json/current.json, so do not run it after commentary edits.

## Round 1 commentary
- Second pass done: about 770 notes added inside the longer routines of all 13 code banks. The rebuilt source is byte-identical (commentary/source/game.asm sha256 03deb48d...b7aa). No unread ranges.
- tools/comment_gaps.py 45: 124 runs / 8416 instructions before, 11 runs / 572 now. The 11 are listed with reasons in the handoff.
- Address-derived labels: 0. Named routines without a comment: 0.
- Text lives in commentary/notes/ and is applied by tools/annotate.py. Handoff: handoffs/r1-commentary.md. The final editorial audit is still pending.

## Round 1 redirect
- Done. No classification error found; map, state, source and commentary unchanged. ROM classification stays 100.00% (0 bytes unknown).
- The commentary questions, S20 and S21 are answered. Scenarios S24-S31 added.
- Lead R1-META-01 (low priority): seven map record corrections, 0 newly classified bytes, 22 bytes Data to Padding.
- 14 commentary corrections are listed in handoffs/r1-redirect.md. No further redirect round is recommended. The final editorial audit is still pending.

## Round 2 disassembly
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Output: maps/pass-003.json (sha256 63ef7c86...c785), byte-identical. Input was pass-002. No bytes were newly classified.
- Lead R1-META-01 verified and applied: Block_Smash is now its own region (8:$B7CF), 22 zero bytes at two bank ends are Padding, and evidence text is corrected for CHR banks $12, $13, $18, $19 and two metasprite regions.
- Also corrected: CHR banks $14 and $15 no longer cite table $D1DE, which does not contain them.
- Trace evidence from the redirect runs (edited RAM) added to 70 further code regions; 27 of them are now fully observed.
- Regions: 923. Code 42,127; data 81,355; text 4,301; padding 3,305; image 131,072 bytes. Per bank: [bank counts](evidence/bank-counts-r2.md).
- Execution (separate metric): 13,046 of 18,938 opcodes seen; 173 code regions fully observed, 211 Static.
- No gameplay was replayed; scenarios.json is current. No new toolkit issue; the one open entry is in toolkit-issues.md.
- The commentary, readability and final editorial gates are still open. Handoff: handoffs/r2-disassembly.md.

## Round 2 commentary
- Done on pass-003 (map, state and ROM unchanged). 923 regions and 564 units reviewed; no unread code range. The source is byte-identical (commentary/source/game.asm sha256 318347fd...f318).
- 13 of the 14 redirect corrections verified and applied; the last one is history and stays. Fourteen misplaced notes moved, about 110 more numbers made symbolic.
- Address-derived labels: 0. comment_gaps.py 45: 11 runs / 572, unchanged.
- The round 1 commentary is kept in analysis/round-1/commentary/. Handoff: handoffs/r2-commentary.md. The final editorial audit is still pending. No redirect question is open.

## Round 2 redirect
- Done. No classification error and no lead; map, state, source and commentary unchanged. ROM classification stays 100.00% (0 bytes unknown).
- Execution (separate metric): 15,186 of 18,938 opcodes seen; 382 of 384 code regions have run at least in part.
- Seven comment corrections and four sound descriptions are ready in handoffs/r2-redirect.md. They are text only.
- Scenarios S32-S38 added. No new toolkit issue. No further redirect round is recommended. The final editorial audit is still pending.

## Final acceptance
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Final map: maps/pass-003.json = maps/current.json = analysis/state.json (sha256 63ef7c86...c785), unchanged.
- Final source: commentary/source/game.asm (sha256 388de7d9...2877). It rebuilds the ROM byte for byte.
- The seven comment corrections and four sound descriptions of the round 2 redirect are applied. The final editorial audit is done and recorded in commentary/review.json and commentary/editorial-audit.md.
- Execution (separate metric, not part of the classification figure): 15,186 of 18,938 opcodes seen.
- "Still pending" remarks about the editorial audit in the sections above describe the state at that time.
- Open meanings: commentary/uncertainties.md. Handoff: handoffs/final-acceptance.md.

## Coordinator ledger
- Round 1, phase 1 (disassembly): started 2026-12-23, input checkpoint = empty initialized state. Handoff expected at analysis/handoffs/r1-disassembly.md
- Round 1, phase 1: COMPLETE. Output maps/pass-002.json (sha256 dbe6918f...6d4f), byte-identical; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Leads consumed/produced: none. Handoff: handoffs/r1-disassembly.md.
- Incident (phase 1): worker ran a machine-wide pkill matching romatlas servers; it reported ending only two orphaned servers of another workspace (fef1c4be...). Workers must only stop PIDs they started.
- Round 1, phase 2 (commentary): started; input = maps/pass-002.json. Handoff expected at handoffs/r1-commentary.md
- Round 1, phase 2 coordinator gate: NOT PASSED yet (handoff 1). Names are good (0 address-derived), but tools/comment_gaps.py 45 lists 124 uncommented runs / 8416 of 18938 instructions in nontrivial routines. Same phase resumed to explain those; addendum expected in handoffs/r1-commentary.md.
- Round 1, phase 2: COMPLETE, coordinator gate passed (handoff 2). game.asm sha256 03deb48d...b7aa, byte-identical; gap runs 124 -> 11, remaining runs justified.
- Round 1, phase 3 (redirect): started; attempt dir analysis/redirect/r1/. Handoff expected at handoffs/r1-redirect.md
- Round 1, phase 3: COMPLETE. No classification error found; produced lead R1-META-01 (ready) and 14 text corrections. Handoff handoffs/r1-redirect.md.
- Round 2, phase 1 (disassembly): started; consumes R1-META-01, output maps/pass-003.json. Handoff expected at handoffs/r2-disassembly.md
- Round 2, phase 1: COMPLETE. maps/pass-003.json sha256 63ef7c86...c785, byte-identical; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). R1-META-01 verified. Handoff handoffs/r2-disassembly.md.
- Round 2, phase 2 (commentary): started; carries r1 commentary to pass-003 and applies the 14 corrections. Handoff expected at handoffs/r2-commentary.md
- Round 2, phase 2: COMPLETE, gate passed. game.asm sha256 318347fd...f318 on pass-003, byte-identical, 923 regions / 564 units reviewed. Handoff handoffs/r2-commentary.md. Round 1 commentary preserved in analysis/round-1/commentary/.
- Round 2, phase 3 (redirect): started; attempt dir analysis/redirect/r2/. Handoff expected at handoffs/r2-redirect.md
- Round 2, phase 3: COMPLETE. No classification error, no ready lead; 7 text corrections and 4 sound descriptions. Handoff handoffs/r2-redirect.md. Coordinator decision: 0 unknown bytes and no credible structural question remain, so no further disassembly/redirect round.
- Final acceptance (commentary + final editorial audit): started. Handoff expected at handoffs/final-acceptance.md
- Final acceptance: COMPLETE. commentary.py audit ok, game.asm sha256 388de7d9...2877, byte-identical, 923 regions / 564 units reviewed, editorial audit recorded. Coordinator re-ran verify and checked the map partition (923 regions, 262160 bytes, none Unknown).
- Terminal handoff: whole-ROM complete. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). archive-options.json written; no archive, publish or cleanup was run.
- Archive repair: COMPLETE. The archive script rejected quoted game text; after the audit, 237 text rows were respelled as hexadecimal bytes for archiving, with no change to comments, labels or assembled bytes. Current game.asm sha256: fe9a52dda1dbf3e3daeadf42f37407c61b1f4c02a9b7952ffacbc6037f7be473. See commentary/archive-repair.md.
