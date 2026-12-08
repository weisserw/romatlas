# Commentary progress

## Round 1 commentary (2026-12-07) — complete for current classified source

Baseline: prepared from checkpoint round-01-disassembly (map sha256 6cdba8a6...), frozen in
before/ and reading-before.asm.

Method: source/game.asm is produced from the frozen before/game.asm plus the annotation files in
notes/ by tools/gen.py (labels, symbolic operands, comments and merged .org blocks only; bytes are
unchanged). Edit notes/*.txt and rerun `python3 tools/gen.py`, then `tools/review.py` (refreshes
review.json records) and `commentary.py verify`. Hand edits to source/game.asm are also allowed but
are overwritten by a regeneration; keep notes/ as the record of naming/comments.

Scope covered: all classified code (banks 3-7, 12,825 instructions) and all classified data
(header, vectors, bank table, jump tables, CHR page runs in banks 0-2); all phase-1 unknown ranges
carry boundary/role notes or the names of the tables code reads from them.

- 398 global routine/entry labels, 1,228 local branch labels (1,142 descriptive, 86 generic
  @skip/@loop/@return inside already-described routines), 221 data-table labels, 0 auto names
  (no Sub_/Data_ fallbacks left), every operand into RAM, registers, ROM tables and
  runtime-banked windows is symbolic. RAM map: notes/ram.txt (zero page, object arrays
  $0600-$07FF as 16-slot fields, HUD/VRAM buffers, sound driver state).
- Jump tables emitted as .lobytes/.hibytes/.word of handler labels (object handlers, player states,
  block handlers, boss/spider/thrown-block phases, pickups, sound command tables, vectors).
- review.json: all 496 scaffold entries reviewed with summary/source; 596 units.
  editorial_audit remains pending (final acceptance is a separate gate).

Verification: `commentary.py verify` ok, byte_identical=true (verification.json;
analysis/round-01-commentary-verification.json). Reading copy refreshed (reading-after.asm).

Interpretations are tentative where noted in source comments ("probably", "inferred",
"mechanics only"); see uncertainties.md.
