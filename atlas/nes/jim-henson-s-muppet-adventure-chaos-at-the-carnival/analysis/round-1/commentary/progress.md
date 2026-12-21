# Commentary progress

## Round 1 (checkpoint pass-001b, baseline unchanged) — COMPLETE for current-source readability

Scope: all 16 PRG bank files plus ram.inc / hardware.inc / game.asm. Every routine has a
purpose header (plus a mechanism/consumer detail where nontrivial), branch labels are named
by condition/effect, RAM/constant symbols are descriptive, and every Data/Unknown chunk has
a format/role note or an honest "unclassified, role unknown" note with what was checked.
No placeholder (Lbb_/Dbb_/ram_) or address-like symbol remains (tools/check.py TOTAL 0; same
regex as the audit's naming check).

History of this pass:
- Wave 1/2 (interrupted ~22:49 UTC): fixed bank 14/15, menu/CHR banks 0-3, maze 6, space 8/9,
  river 12/13 completed; car 4/5 and cave 10/11 renamed but uncommented; bank 7 unannotated.
  Those edits were assessed (build byte-identical, quality spot-checked) and kept.
- Resume (this invocation): bank04/05 (120 routine headers, 90 chunk notes, constants,
  CAR_FADE_* -> CAR_FADING_* to avoid a hex false positive), bank10/11 (79 headers, 73 chunk
  notes, CAVE_GRAVITY / CAVE_TYPE_PUSH_BOSS / CAVE_PB_*, Cave_LoadCaveBgChr ->
  Cave_LoadSpriteChrBlocks), bank07 (full layout notes; new zero-length label
  Maze_FirstLevelWalls used by bank 6 as #<Maze_FirstLevelWalls).
- Corrected a shared-format error: fixed-bank SpawnObjectFromTable/ResetObjectPosition read
  spawn records as [type, y/4, x/4] (Y first); ram.inc, bank15, bank00 and bank06 comments
  said x first. ram.inc textBuffer role confirmed (NEWS FLASH 1-char buffer).

Review records: review.json scaffold unchanged (1144 entries); all entries now have
status=reviewed with summary/source, plus 1059 routine/data units (all reviewed), filled by
tools/fill_review.py + tools/fill_review_labels.py from the source comments.
editorial_audit stays pending (final acceptance only; audit not run).

Verification: commentary.py verify -> byte_identical=true, ok=true (2026-12-20 ~23:21 UTC);
reading-after.asm refreshed.

Deferred / open (not readability gaps): structural questions for redirect are in
notes/{fixed,menu,river,car,cave}.md and summarised in analysis/handoffs/round-1-commentary.md.
Whole-ROM classification is unchanged (66.81%).
