# Progress ledger (coordinator)

Objective: goal.md workflow (disassembly -> commentary -> redirect, sequential workers).

## Round 1
- Phase 1 disassembly DONE (result below); it was RESUMED 2026-12-23 04:40 after a session interruption.
- Input checkpoint: maps/baseline.json (raw baseline, verified).
- Recovered intermediate checkpoint: maps/round-01-static.json / generated/round-01-static
  (byte-identical, analysis/round-01-static-verification.json). maps/current.json and
  analysis/state.json are identical to it.
- Recovered map totals: 586 regions, 262160/262160 bytes classified, all Static provenance
  (Image 118784, Data 98657, Padding 27365, Code 16774, Text 580). Needs phase acceptance review.
- Interrupted: artificial-state stage tour (tools/bot.py; logs scratch/bot{0,1,8}.log).
- Not yet written at interruption: scenarios.json, gameplay.md, investigation.md,
  evidence/coverage.json, phase handoff.
- Coordinator accepted phase 1 (tiling, map/state hashes, ROM hash rechecked). Phase 2 commentary: IN PROGRESS (input checkpoint round-01). Phase 3 redirect: not started.
- Idle daemons 2039013/2041926 and scratch/ stay as they are: cleanup was denied by the permission system; do not retry it by other means.

### Phase 1 result (disassembly worker, 2026-12-23)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Per bank classified/unknown: header 16/0; PRG0-PRG7 16384/0 each; CHR 131072/0.
Code bytes per PRG bank 0-7: 7, 7, 7, 97, 3292, 75, 7, 13282.
- Checkpoint: maps/round-01.json, generated/round-01, analysis/round-01-verification.json (byte-identical).
- Review: investigation.md. Bank 6 tail corrected from Padding to Data; evidence texts made exact;
  reset/helper labels split. No ambiguous range found.
- Coverage: 6029/7457 instructions (3804 natural), analysis/evidence/coverage.json.
- Gameplay: all 9 stages, ending, credits, game over/continue visited (artificial); boot to an early 1-1 wave natural.
- Leads: none incoming; Q1-Q5 open (semantics/reachability). No toolkit issues found (analysis/toolkit-issues.md).
- Handoff: analysis/handoff-round-01-disassembly.md.
- NOT DONE: stopping the two idle rpc daemons (PIDs 2039013, 2041926) and cleaning scratch/; the command was
  denied by the permission system. See the handoff.
- Whole-ROM byte classification is complete; commentary/readability gates are not started.

### Phase 2 result (commentary worker, round 1, 2026-12-23)
- Readability complete for all classified source: 587/587 regions, 279/279 code units reviewed.
- commentary.py verify: byte-identical, SHA-256 unchanged. Naming check: no issue. Reading copy refreshed.
- editorial_audit left pending for final acceptance; audit not run.
- Source is rendered from tools/notes/ by tools/apply_notes.py; see commentary/progress.md before editing.
- Open meanings: commentary/uncertainties.md. Redirect leads: analysis/handoff-round-01-commentary.md.

### Coordinator
- Phase 2 commentary gate ACCEPTED (587/587 regions, 279/279 units; source sampled; naming check clean; verify re-run byte-identical).
- Phase 3 redirect: IN PROGRESS, attempt analysis/redirect/round-01/, input checkpoint round-01. Final editorial audit still pending (after redirect).

### Phase 3 result (redirect worker, round 1, 2026-12-23)
- Attempt analysis/redirect/round-01/: findings.md, handoff.md, logs, frames. No map, state, source, commentary or ROM edit.
- Q4-Q11 answered, Q1-Q3 exhausted (leads.json). One ready lead: C1, a one-byte boundary correction in bank 3.
- Main find: CHR banks 29-30 hold $D000-$EFFF of an older build of PRG bank 7.
- Stage 1-1 cleared with controller input only (snapshot-assisted). Rare script handlers all fetched (artificial).
- Next: short disassembly step for C1, then the commentary corrections in handoff.md section 2. No further redirect needed.

### Coordinator
- Phase 3 redirect round 1 ACCEPTED (handoff analysis/redirect/round-01/handoff.md; C1 pointer count re-derived by coordinator from ROM bytes).

## Round 2
- Leads consumed: C1. Input checkpoint round-01.
- Phase 1 disassembly: worker pass DONE (result below), awaiting coordinator review.
- Phase 2 commentary: pending (redirect handoff section 2 corrections). Phase 3 redirect: pending.

### Phase 1 result (disassembly worker, round 2, 2026-12-23)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Per bank classified/unknown: header 16/0; PRG0-PRG7 16384/0 each; CHR 131072/0.
Code bytes per PRG bank 0-7: 7, 7, 7, 97, 3292, 75, 7, 13282 (unchanged).
- Checkpoint: maps/round-02.json, generated/round-02, analysis/round-02-verification.json (byte-identical); 588 regions.
- C1 verified and applied. Nine evidence texts corrected; no label or kind of an existing range changed except the C1 split.
- Coverage: 6292/7457 instructions (3804 natural, 2488 artificial only). Fetched per PRG bank 3/4/7: 18, 1249, 5025; other banks 0.
- No new gameplay (already covered in scenarios.json). No toolkit issue found (analysis/toolkit-issues.md).
- commentary/ not touched; it still matches round-01 and needs re-baselining.
- OUTSTANDING: PIDs 2039013 and 2041926 still run and scratch/ is not cleaned (cleanup denied by the permission system, not retried).
- Handoff: analysis/handoff-round-02-disassembly.md.

### Coordinator
- Round 2 phase 1 ACCEPTED (checkpoint round-02). Phase 2 commentary round 2: IN PROGRESS (re-baseline on round-02; preserve old commentary at analysis/round-1/commentary/; apply redirect handoff section 2).

### Phase 2 result (commentary worker, round 2, 2026-12-23)
- Re-baselined on round-02. Old commentary preserved in analysis/round-1/commentary/, its notes in analysis/round-1/notes/.
- Readability complete for all classified source: 588/588 regions, 279/279 code units reviewed.
- 15 of 15 redirect corrections applied, bank 3 split included. Four stale names replaced with the suggested ones.
- Notes inside routines 134 -> 511; longest stretch without one 157 -> 29 instructions.
- commentary.py verify: byte-identical, SHA-256 unchanged. Naming check: no issue. Reading copy refreshed.
- editorial_audit left pending; audit not run.
- One new lead (zero bytes): lost page crossing in DrawMetasprite for sprites clipped at the bottom.
- Handoff: analysis/handoff-round-02-commentary.md.

### Coordinator
- Round 2 phase 2 gate ACCEPTED (588/588, 279/279, byte-identical, sampled). Phase 3 redirect round 2: IN PROGRESS, attempt analysis/redirect/round-02/ (DrawMetasprite page-crossing question + terminal rejection review).

### Phase 3 result (redirect worker, round 2, 2026-12-23)
- Attempt analysis/redirect/round-02/: findings.md, handoff.md, logs, frames. No map, state, source, commentary, notes or ROM edit.
- Page-crossing lead (Q12) confirmed in play with controller input only; effect nearly invisible.
- New (Q13): last-life death in a pit can hang the game, one phase in 20; reproduced with controller input only.
- Commentary spot check: seven statements to correct, four to extend (lead E1, handoff.md section 2).
- Terminal rejection review done. No classification change and no further redirect round proposed.
- Next: one commentary pass for E1, then the final audit. The two old daemons and scratch/ were left alone.

### Coordinator
- Round 2 redirect ACCEPTED (analysis/redirect/round-02/handoff.md). Rejection review inspected: Q1-Q3 and the other residuals concern original purpose or coverage only; no rejection rests on missing execution alone; no classification lead. Entry 13 of the game-state table = $75C4 re-derived from ROM bytes.

## Round 3 (final acceptance)
- No map change (checkpoint round-02 stays current), so no disassembly step.
- Phase 2 commentary (result below): lead E1 (corrections in redirect round-02 handoff section 2), accuracy check of routines not covered there, final editorial audit.
- Redirect afterwards: only if this pass raises a new concrete lead; otherwise the round 2 terminal review is reused.
- Phase 2 result: DONE. All 13 table rows of redirect round-02 section 2 and its uncertainties note applied, each re-checked in the code.
  Accuracy check of the remaining routines and data headers: 23 wrong statements and 5 misleading labels, placements or
  wordings, all fixed. Editorial audit recorded as reviewed; verify, read and audit pass (588 regions, 279 units, byte
  identical). No new lead with classification effect. Details: analysis/handoff-round-03-commentary.md.

### Coordinator: TERMINAL HANDOFF
- Round 3 ACCEPTED. No ready lead remains; the round 2 terminal rejection review is reused, so no further redirect.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Whole-ROM classification, commentary, final audit and byte-identical verification are complete. See analysis/final-handoff.md.
- archive-options.json written. Archive not run. Daemon and scratch cleanup outstanding (denied; not retried).
- Final format fix (coordinator): 20 quoted string rows in game.asm became .incbin rows with the text in a comment, because
  scripts/archive.py refuses string literals. Changed in tools/apply_notes.py; re-rendered; verify, read and audit pass again.
  A temporary recipe/restore check with the archiver's own functions reproduced the source tree exactly. No archive was made.
