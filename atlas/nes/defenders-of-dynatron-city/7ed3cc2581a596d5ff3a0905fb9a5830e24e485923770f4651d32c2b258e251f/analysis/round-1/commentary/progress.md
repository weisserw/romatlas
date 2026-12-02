# Commentary progress

## Round 1 (2026-12-02) - complete for current classified source
- Prepared from checkpoint pass-001 (prepare verified the frozen before/ byte-identical).
- Method: hand-written annotation files commentary/notes/*.ann (RAM/hardware symbols, routine and
  branch labels, block comments, notes, data labels, unknown-block notes) applied to the frozen
  before/game.asm by analysis/tools/commentate.py (labels/operand spellings/comments only; every
  rebuild verified byte-identical).  analysis/tools/review_update.py fills review.json from the result.
  To continue editing, either edit the .ann files and re-run commentate.py, or edit source/ directly
  (then the .ann files are only history - do not re-run the tool over hand edits).
- Coverage: all 513 code regions (25,527 B, banks 3/5/8/9/10/11/12/13/14/15): 1715 code labels
  (12 mechanical branch names), 325 routine/block comments, 232 RAM/hardware equates, 43 named
  ROM data tables (CPU-anchored labels), 46 resolved cross-bank call targets; every code run has a
  header or continuation note.  All data blocks carry a note (with code consumers when found); all
  unknown blocks carry a boundary/uncertainty note, 11 with concrete leads.
- review.json: all 1450 scaffold entries reviewed with summary/source; 322 routine units plus
  per-region part units; editorial_audit left pending (final acceptance only).
- Verification: commentary.py verify -> byte_identical true (commentary/verification.json);
  reading copy refreshed (commentary/reading-after.asm).
- Unresolved: see uncertainties.md and the round-1 commentary handoff (redirect questions).
