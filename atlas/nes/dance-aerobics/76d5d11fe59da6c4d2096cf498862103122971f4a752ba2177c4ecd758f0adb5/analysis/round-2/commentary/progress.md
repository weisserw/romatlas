# Commentary progress

## Round 2 (2026-11-30) - complete current-source readability pass (carry-over)

- Baseline: map changed (pass-002, sha256 779fda29...); the entire round-1 commentary was preserved
  at analysis/round-1/commentary/ (plus generator copies in analysis/round-1/tools/) and a fresh
  baseline was prepared (244 scaffold regions).
- Carry-over: source regenerated from the new before/game.asm with the round-1 annotation file
  (analysis/tools/cm_notes.txt) via analysis/tools/cm_build.py; the generator keys names/comments
  by bank + CPU address, so all round-1 labels/comments carried (comment-line diff vs round 1 shows
  only intended changes). 213 scaffold entries match round-1 ranges exactly; 31 changed entries
  (provenance re-splits, $AFFF-$B154 merge, move-list split, PadMarkerSprite, $AEA2) were re-reviewed.
- Changes: SetStateFromA label/code at $B14E (constants removed); PadMarkerSprite data comment;
  $AEA2/$F858 honest unknown notes; RoutineCounts, MoveList_L0..L11, MoveListPtr, MoveVariantPtrs
  headers; L008 corrections (GameMode-indexed level/scene tables, menu buttons 1-4, Level ranges,
  Studio = scoring classes, RoutinesLeft display-only, class ends at move-list terminator, Select
  counts as pass, crown ending/GameMode 3, SessionFlags bits 4/3 never set).
- review.json: refilled by analysis/tools/cm_review.py (244/244 reviewed, 484 units; move-list
  summaries written from source, not the inaccurate phase-1 Level-3 evidence). editorial_audit pending.
- Verification: commentary.py verify -> byte_identical true; reading copy refreshed.
- Deferred ranges: none. Open questions: uncertainties.md.

## Round 1 (2026-11-30)

See analysis/round-1/commentary/progress.md.
