# Round 5 commentary handoff (checkpoint pass-005)

- Status: current-source readability COMPLETE for pass-005. The map changed vs the round-4 baseline (L-016/L-003), so the
  whole round-4 commentary was preserved at analysis/round-4/commentary/ (rounds 1-3 untouched) and a fresh baseline
  prepared (1194 scaffold entries). Editorial audit intentionally pending (final acceptance).
- Carried by physical range: notes/*.txt, progress.md, uncertainties.md. Invalidated/redone: banks 0-5 layout blocks (79 new
  sub-regions) and bank 8 script-area blocks; each new block has a role/format note with stated limits (see
  commentary/progress.md "Round 5").
- Symbols: map labels kept for new sub-blocks; D notes override where both exist (Bank4BlockSetListPtr at 4:$8022 - the old
  RleNametableImagePtr name was wrong, the word is the block-set list pointer; HitReactionScriptPointers at 8:$8F33).
  Renames: LoadHitReactionScript, FarLoadHitReactionScript(+Export), HitReactionScriptTablePtr; WeaponHitsObject branches.
- L-016/L-003 notes applied; L-017 applied (leads.json L-017 -> done). Redirect editorial list items fixed: 8:$8F33,
  8:$9043, 8:$9E3F, LowerAreaSpawnLists end, bank 0-5 "not split yet" notes, VramScripts index 6. Remaining optional items:
  stage-skip type identities ("probable") and stage-name area naming (Q3/Q4, deferred cosmetic).
- Verification: commentary.py verify byte_identical=true; reading-after.asm refreshed; review.json 1194/1194 reviewed,
  1136 units; cgaps.py all zero. Remaining ranges: none. Local tool change: cgaps.py INDEXED (old copy in analysis/round-4/).
- Questions for redirect (readability only; none blocks classification):
  - Bank 4 screen-map pointers 3/4 ($91EA/$91C5) and bank 5 bytes $9669/$9680: no area record reads them. Leftover maps?
    Bounded check: none needed for structure; optional read-watch during a bank-4/5 area load.
  - Type0AObjectScript (8:$9FEB): operand layout of commands $3B/$11 assumed; a one-object trace would confirm the effect role.
  - Projectile type 1 in WeaponHitsObject keeps flying (script step 1) on a survived hit; which weapon is type 1?
  Residual unknown bytes 15:$F65E / 15:$FFDC unchanged. No toolkit issues.
