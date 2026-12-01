# Commentary progress

## Round 1 (2026-11-30) - complete current-source readability pass

- Baseline: prepared from pass-001 (maps/current.json = analysis/state.json, sha256 e21613d3...).
- Scope: ALL classified source (192 code regions, 35 data, 11 padding, CHR image) plus notes for
  the 3 unknown ranges. Every routine has a descriptive label and header comment; branch
  targets have descriptive local labels (no address-only labels remain); all CPU RAM operands
  except the RAM-clear store to $0700 use named variables (with range-scoped aliases where
  routines reuse scratch cells); hardware/MMC1 registers, ROM tables and pointer immediates are
  symbolic.
- Method: source is produced from the frozen before/game.asm by analysis/tools/cm_build.py
  using the hand-written annotation file analysis/tools/cm_notes.txt (labels, comments,
  operand overrides, RAM map). Edit the notes and rebuild rather than hand-editing
  source/game.asm, or hand-edit and stop using the generator. review.json is filled by
  analysis/tools/cm_review.py (242 scaffold entries reviewed, 477 units). editorial_audit
  remains pending (final acceptance not run).
- Data: generic data kept generic; consumer-anchored table labels added inside existing
  regions (Sound_Data dance tables, dance-engine class tables, Pad Antics tables, palettes,
  sprite definition tables) without changing classification.
- Verification: commentary.py verify -> byte_identical true (final run after the last edit);
  reading copy refreshed (commentary/reading-after.asm).
- Unresolved dependencies / redirect questions: see uncertainties.md and
  analysis/handoffs/round-001-commentary.md.
- Deferred ranges: none.
