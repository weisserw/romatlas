# Commentary progress

## Final acceptance (round 2, pass-002, 2026-12-21) — ACCEPTED, audit passed

Scope: the existing pass-002 commentary (checkpoint unchanged, no re-preparation). Lead L018
(C1-C10 from analysis/handoffs/round-2-redirect.md) applied to source comments, notes/*.md and
uncertainties.md; final editorial review; `commentary.py audit` passed (byte_identical=true,
1426 reviewed regions, 1722 reviewed units, editorial_audit reviewed with findings).
Editorial fixes: carStageFlag5 -> carUnreadStartFlag (offset-derived suffix); Maze_CtrlWaitClear
`cmp #$1e` -> MAZE_FINAL_LEVEL; Space_LaunchPlayerShot header. review.json source line refs and
affected summaries refreshed (tools/refresh_review_final.py, tools/final_summaries.py).
Details: analysis/handoffs/final-acceptance.md. Remaining readability gaps: none.

## Round 2 (checkpoint pass-002) — COMPLETE for current-source readability

Map changed pass-001b -> pass-002 (100.00% classified, 634 new regions), so:
- The entire round-1 commentary directory was preserved at analysis/round-1/commentary/
  (copied and diffed identical before removal; nothing overwritten).
- `commentary.py prepare` made a fresh verified baseline on pass-002 (1426 scaffold
  entries; before/, baseline.json, phase1-state.json frozen).
- tools/carry.py merged round-1 source with the pass-002 listing by physical range:
  790 regions identical in (start,end,kind) kept their reviewed round-1 text; 347 changed
  spans (43,602 bytes) were regenerated from pass-002, with round-1 labels re-inserted at
  their physical offsets and round-1 comments carried for revision. Round-1 equates that
  pass-002 now defines as labels were dropped; two were one byte past the new map label
  (Menu_ColourSets, Cave_PaletteSets) and their pointer immediates became Label+1.
- tools/symbolize2.py symbolized new-code operands (916 replacements, 141 placeholders);
  tools/wordlists.py decoded 164 redirect word lists and labelled their targets.
- Six area workers (menu 0-3; car/river 4/5/12/13; maze 6/7; space 8/9; cave 10/11;
  fixed 14/15 + ram.inc) then brought every changed span and all stale text in their
  files to the standard: no [r1]/[r2 carry] markers, no placeholders, every new routine
  named with a purpose header (+ mechanism detail when nontrivial), local branch labels,
  notes on every data region, redirect corrections applied (car goal handler 37065..37124,
  cave 30 spawn pointers and $A5EC-$A60B code / page-cross reads, VRAM helper $E95B, SFX
  script engine, $956B space stream table, Space_ScreenSpawnPtrs 34 entries, menu colour
  sets $8F36, unread sprite-layout header bytes, Maze_ItemTemplates words 0-3).
- Coordinator: ram.inc gained stageVar15/16/18/26, vramCopySrc/Addr/Len and menuTimer
  (moved from bank00.asm since the fixed bank uses it).

Review: review.json scaffold intact (1426 entries) and all reviewed; 1722 units
(1476 label units + 246 continuation units for code regions without a label), all reviewed, regenerated from the source comments
(tools/fill_review.py, fill_review_labels.py, fill_review_r2.py). Each entry/unit carries
review_round: 1 (791 entries whose region is unchanged, text carried) or 2 (635 entries
rewritten this round). editorial_audit stays pending (final acceptance only; audit not run).

Verification: tools/check.py TOTAL 0; `commentary.py verify` byte_identical=true, ok=true
(commentary/verification.json); reading-after.asm refreshed with `commentary.py read`.
input/game.nes sha256 unchanged.

Deferred / open (not readability gaps): see notes/*.md and
analysis/handoffs/round-2-commentary.md (structural questions for redirect).
Remaining readability gaps: none.

## Round 1 (pass-001b)
Complete; archived with its progress log at analysis/round-1/commentary/progress.md.
