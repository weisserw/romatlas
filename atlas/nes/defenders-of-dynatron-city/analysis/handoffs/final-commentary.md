# Final commentary handoff (checkpoint pass-005)

## Status
COMPLETE.  Current-source readability covers all classified source, the final editorial review is
recorded, and `commentary.py audit` passes (strict inventory/editorial gate + fresh byte-identical rebuild +
refreshed reading copy).

## Classification (stated separately from commentary)
- Evidence-backed classification (Static/Observed provenance): 262153 B.
- USER-DIRECTED MANUAL FALLBACK (provenance Manual, kind Data): 7 B in 5 runs (lead L-026):
  physical 104716+1 (b12 $98FC), 112686+2 (b13 $B81E-$B81F), 117364+1 (b14 $CA64), 118866+1 (b14 $D042),
  124937+2 (b15 $E7F9-$E7FA).  Generic data, meaning unknown; NOT observed or statically proven.  The
  code-vs-data ambiguity from the L-026 rejection review (analysis/handoffs/round3-redirect.md) is unresolved;
  each run may be an unreferenced RTS / stub.  See analysis/handoffs/final-fallback.md.
- Unknown: 0 B.  Commentary did not change classification.

## Preparation and carry-forward
- Map changed pass-004 -> pass-005 (maps/current.json = analysis/state.json = maps/pass-005.json, sha256
  253b9938...795f2f).  The entire round-4 commentary/ was moved (not copied, disk ~1.1 GB free) to
  analysis/round-4/commentary/ with analysis/round-4/labels-round4.json; earlier rounds untouched under
  analysis/round-{1,2,3}/.  commentary/ re-prepared from pass-005 (prepare byte_identical true, 1571 entries).
- notes/*.ann re-applied with analysis/tools/commentate.py; all labels/heads/notes land unchanged.
  Review credit carried for 1517 entries (`carried_from: round-4`); 54 entries whose source text changed were
  re-reviewed (`reviewed_in: round-5`), including the 5 fallback entries, each with a
  `ManualFallbackData_<offset>` unit stating the manual fallback.

## Changes this round (examples)
- Fallback bytes: notes rewritten to "generic data, meaning unknown; user-directed manual fallback, not
  evidence-backed; may be an unreferenced RTS/stub per L-026"; stale unknown notes, the file-header "Unknown
  blocks" line and the ThinkType28 "bytes in between are unclassified" note replaced.  No labels invented.
- Editorial fixes: SetPartAnimD8C1/DDC1 -> SetPartAnimFromSetA/B; SetObjFrameFromD8C1/SetObjFrameFromTable ->
  SetObjFrameFromSetA/B; CallBank11Ba8a -> CallDrawSpritePicture; FillFF24 -> WriteBlankTiles24.  Labelled
  AnimFrameTblA/AnimFlagsTblA/AnimTimerTblA ($D8C1/$D9C1/$DAC1), AnimFrameTblB/AnimFlagsTblB/AnimTimerTblB
  ($DDC1/$DEC1/$DFC1), ObjRecordAnim/Frame/Type/Gfx (bank 9 $AEB1-$AEC0); named APU_CH_CTRL/SWEEP/TIMER_LO/
  TIMER_HI ($4000-$4003, X = channel*4) and APU_DMC_FREQ; AttrAddrLo now 5 bytes; 10 address-only
  cross-references replaced by labels; 9 helper heads added; ScriptTintAndMove bank-seam unit added.
  Full list: commentary/editorial-audit.md.
- Workspace-local helpers changed: analysis/tools/commentate.py (header text, manual-fallback gap note),
  analysis/tools/review_update.py (round-4 prior path, fallback summaries/units, bank-seam units).

## Audit and verification
- `python3 /root/romatlas/scripts/commentary.py audit <workspace>`: ok=true, byte_identical=true,
  reviewed_regions=1571, reviewed_units=840, editorial_audit=true (commentary/audit.json).
- `commentary.py verify`: ok=true, byte_identical=true; game.asm sha256
  bdf6757d0d24ab00d4b254a1171bda5b3609614f2b7e7b25917608843c186a23 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm.  input/game.nes unchanged; toolkit unchanged.

## Unresolved meanings (documented in source and commentary/uncertainties.md)
- The 7 manual-fallback bytes (code vs data, see above).
- Roles of $D7C1/$DBC1 and $DCC1/$E0C1 (read only by HeroKnockOutCheck); extents of the animation tables.
- ObjRecord records 1-3; the two parallel bank-15 records $E5F2-$E665 / $E6F2-$E765; ~340 raw operands into
  generic data blocks whose format is not established (consumer notes in source).
- Tentative readings kept tentative (PlayPauseSound, caller-less L-017 routines, ClearNametable1IfWide,
  BuildShadowSprites visuals).

## Remaining ranges
None.

## Files
commentary/source/game.asm, commentary/notes/*.ann (new 25-final.ann), commentary/review.json,
commentary/editorial-audit.md, commentary/uncertainties.md, commentary/progress.md, commentary/audit.json,
commentary/verification.json, commentary/reading-after.asm; preserved analysis/round-4/commentary/.
