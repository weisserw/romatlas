# Commentary progress

## Round 1 commentary (2026-12-06) - complete for current source

- Input: checkpoint pass-002 (maps/current.json == maps/pass-002.json, map sha256 72c54984...).
  Prepared with `scripts/commentary.py prepare` (fresh rebuild byte-identical).
- Method: commentary/source/game.asm is produced from the frozen before/game.asm by
  analysis/tools/cmtbuild.py using the names/comments in analysis/tools/cmtnotes.py
  (labels, RAM/register/constant symbols, .org context for data/unknown blocks, split
  .incbin at table starts; no byte changes). Re-run: `scratch/cmt/build.sh` (builds into
  scratch, assembles with ca65/ld65, compares with input) then copy to source/.
  analysis/tools/cmtreview.py refreshes review.json from the built source.
- Scope reviewed: all 611 scaffold entries (439 Code, 18 Data, 1 Image, 153 Unknown).
  * ~190 RAM symbols (zero page, PPU buffer, palette, sound channel fields, 35 object
    arrays) + player-slot aliases; hardware/MMC3 register names; ROM table symbols.
  * All 166 JSR-called routines named with header comments; main states (35 entries),
    NMI handlers (6), bank 11/13 jump tables, PPU commands, object-script opcodes
    (ObjOp_XX/ObjOpX_XX from the decoded 256+54 entry tables), stage-script ops, text
    control codes, player special states, collision helpers.
  * 586 review units (documented routines/tables) recorded in review.json.
  * 94 handler entries carry generated "Mechanical summary (exact purpose not
    established)" comments (writes/calls/branches) instead of invented meanings.
  * Every Unknown block has a boundary note (bank lead) plus the list of classified
    code reads/jumps and decoded table entries that point into it.
- Remaining readability limits (not blocking, recorded for later rounds): 610 local
  branch labels keep address form (LC123, L13_A456) inside documented routines;
  inline comments are sparse (routine-header level); many object-script opcodes are
  explained only mechanically; several RAM names are marked tentative.
- Verification: `scripts/commentary.py verify` ok=true byte_identical=true
  (analysis/round1-commentary-verification.json); reading-after.asm refreshed.
- Changed interpretations vs phase 1: none structural. New facts: see
  analysis/handoffs/round1-commentary.md (bank roles, dispatch tables into unknown bytes).
