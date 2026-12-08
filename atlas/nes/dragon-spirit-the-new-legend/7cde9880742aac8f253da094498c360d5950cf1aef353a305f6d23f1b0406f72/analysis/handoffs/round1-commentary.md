# Round 1 commentary handoff - FINISHED (current-source readability complete; ROM still incomplete)

## Scope / checkpoint
- Input checkpoint: pass-002 (maps/pass-002.json; maps/current.json identical, map sha256
  72c54984432045738910af27e85e3e264441b6c238c2106d12a0b584550a33d9). ROM classification
  unchanged: 91.10% (23339 bytes unknown).
- Prepared commentary/ with `scripts/commentary.py prepare` (frozen before/, reading-before.asm).
- Reviewed: all 611 review.json scaffold entries (439 Code, 18 Data, 1 Image, 153 Unknown);
  586 documented units added. No remaining-range list (nothing deferred inside the scope).

## Artifacts
- Editable source: commentary/source/game.asm (14228 lines); reading copy
  commentary/reading-after.asm (refreshed).
- Generator for the source: analysis/tools/cmtbuild.py + analysis/tools/cmtnotes.py
  (names/comments), cmtparse.py; review inventory: analysis/tools/cmtreview.py ->
  commentary/review.json. Rebuild/compare helper: scratch/cmt/build.sh.
- Progress/uncertainties: commentary/progress.md, commentary/uncertainties.md.
- Table targets into unknown bytes: analysis/commentary-table-targets.json (lead L008).

## Verification
- `python3 /root/romatlas/scripts/commentary.py verify .` -> ok=true, byte_identical=true,
  source sha256 eabbfa8d44ebe87d15662b64a0c03cb96b78429ce9e884e48027b661bf891e52
  (analysis/round1-commentary-verification.json). Reading copy refreshed with `read`.
  Final `audit` not run (reserved for final acceptance; editorial_audit stays pending).

## Readability assessment
- Good: architecture overview in the file header; every JSR-called routine (166), main state
  (35), NMI handler, bank 11/13 jump-table entry, PPU command, text code, stage op and the
  decoded object-script opcode handlers are named; all RAM operands use symbols
  (~190 RAM names, 35 object arrays, player-slot aliases, sound channel fields); hardware/MMC3
  registers and windowed ROM tables are symbolic; far calls into $A000 resolve to the
  bank-specific labels.
- Explicit uncertainty: 94 handler entries carry generated mechanical summaries ("exact
  purpose not established"); tentative RAM names are marked in their equate comments;
  Unknown blocks carry boundary notes plus the code/table references into them.
- Weaker spots: 610 local branch labels remain address-form inside documented routines;
  inline comments are sparse (header-level explanations); many object-script opcode
  semantics are mechanical only.

## Findings (for redirect)
- Object-script VM in bank 15: RunObjectScripts/ObjScript_Step ($E1FB/$E25E), 256-entry
  opcode table at $E3D2(lo)/$E2D2(hi) and 54-entry extended table ($E508/$E4D2) - both
  inside Unknown $E2D2-$E53D. 202 handler targets in bank 15 Unknown bytes (L002).
- Stage-event script ($DDEB) with ops $E0-$FA (tables straddle banks 14/15 at $DF08+/$DF23+);
  text interpreter ($C966) with codes $C1-$CE; PPU command buffer executed by bank 13 $A278
  (28 command handlers, 9 in Unknown bytes).
- Data-bank consumers identified (L007 note): banks 0,2,3,4,5,6,7,8,9,10,12 and bank 11 $B600/$B700.
- Bank 1 text/layout records are read through $8000 at $8990 (L001 note).
- MMC3 PRG values are written as $30|bank or $3x (e.g. $3A = bank 10, $39 = bank 9, $3B = bank 11).
- Boot shortcut: holding exactly A+B+Up on pad 2 at power-on skips the prologue (MS10_Boot);
  pad-2 code Up,Up,B,Down,Down,B on the title enables area select (CheatCode $D10B). Useful for
  redirect/scenario shortcuts (unverified at runtime).

## Unresolved questions
- See commentary/uncertainties.md (screen roles of later main states, tentative player/area
  variables, unknown object arrays, bank 1 record format).
- Tail jumps from classified code into Unknown bytes ($C521, $F25E, $BAD6, $AE09, $CE07 ...)
  suggest further code in those gaps (L006/L008).

## Leads
- Produced L008 (dispatch-table targets in Unknown bytes; recipe in analysis/leads.json).
- Updated notes on L001, L007. Toolkit: TK-006 added (analysis/toolkit-issues.md).

## Deferred work
- Final editorial audit (later rounds/final acceptance); descriptive names for local
  branch labels and opcode semantics as evidence improves.
