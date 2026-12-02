# Round 2 commentary handoff

## Status
COMPLETE for all currently classified source at checkpoint pass-002 (99.37% classified, 1652 unknown;
classification unchanged by this phase).  Editorial audit (final acceptance) intentionally left pending.

## Scope
- Map changed pass-001 -> pass-002, so the entire round-1 commentary/ was moved (not copied) to
  analysis/round-1/commentary/ (source, notes, review.json, uncertainties, progress, before/, reading
  copies) plus analysis/round-1/labels-round1.json; commentary/ was re-prepared from pass-002
  (prepare byte_identical true, 1567 scaffold entries).
- All 31,704 code bytes (banks 1, 3, 5, 8-15) and all data/unknown blocks re-emitted from the
  annotation set (commentary/notes/*.ann -> analysis/tools/commentate.py; labels/operands/comments only).

## Carried vs new
- Carried by physical range: every round-1 label/head/note re-applied to the same instruction starts
  (no code was removed or re-split); 1069 review entries with unchanged (offset, length, kind) keep
  round-1 review credit (`carried_from: round-1`); 498 entries reviewed this round (`reviewed_in`).
- Invalidated/rewritten because of new code: 11 unknown-block lead notes, 9 unresolved-call notes
  ($BF50, $AE5B, $BA8A, $BEC8, $BE10 now named calls), and heads/symbols listed in
  commentary/progress.md (RunVramQueue, IRQ vectors, CollectItem fragments, ShowEnding,
  CheckStageClear, Type11, ScriptDrainPower, UpdateSplitScroll, PlayStyle, HeroItemBits ...).
- New (notes files 20-23): ~6.2 KB of code with 380 routine units in review.json overall, e.g.
  InteriorMain (bank 8 $840B, LevelMode 0), PlatformMain ($9A88, LevelMode 1), CheckRoomCleared,
  Level12Script, DrawCityMapMarkers (crosses bank 8/9 seam), CityMapMain (bank 9 $A09F, mode 6),
  Mode7Main ($A6CA), ShowHeroPage ($B7F3), ThinkType12/ChooseChaseDirection (bank 1), BuildSplitSceneRow
  and DrawSpritePicture (bank 11), ScriptDrainPower_Fly/MoveObjXWithWalls (bank 12), ScriptItemPickup,
  NudgeHeroDepth (bank 13), CollectItem/RandomItemBonus, VramJob_Copy16 (bank 14), IrqResetScroll,
  AnimEndNoChange (bank 15); 71 new data labels (room/interior/item/map tables), 11 new RAM symbols.

## Readability assessment
- 2078 code labels, 0 address-only; 296 owner-qualified Skip/Loop/Return branch names (round 1: 181).
  Every routine entry has a descriptive name and a block comment; every code run has a header or a
  gap-aware "Continues X" note; BIT-skip entries are written Label+1 with a "BIT skip" note.
- Numeric RAM operands left only where RAM is reused as scratch ($DE/$DF, marked `raw`) plus the two
  round-1 cases.  Bank-13 speed tables used from bank 12 ($BB14/$BB23/$BB32/$BB41) and bank-9 platform
  tables used from bank 8 stay numeric because their slot has no static bank context (noted inline).
- Weaker spots (tentative prose): game identity of the type-12 scripted character, Var700 timer,
  Var702 "credits", meaning of several message/sound IDs. See commentary/uncertainties.md.

## Verification
`commentary.py verify`: ok=true, byte_identical=true; source game.asm sha256 b5193081...8a38
(commentary/verification.json).  Reading copy refreshed: commentary/reading-after.asm.

## Questions for redirect (structural; nothing reclassified here)
1. Bank 9 $A09B-$A09E (4 B unknown, phys 73899): FindMapLocation scans MapLevelList ($A08B) with
   Y=$13..0, so these are entries 16-19 of a 20-entry table -> extend the data block.
2. Bank 1 Type12ScriptDir anomaly (branches at $BF00/$BF0C/$BF10 into the table): confirm Var70B never
   reaches $E3+/<$D0 values while ThinkType12 runs (latent bug hypothesis).
3. Var700/CheckInteriorTimer (bank 8 $8B53): which interiors set Var700 positive; ending at page $88.
4. Remaining 11 "Continues X ... unclassified" gaps in code islands (e.g. bank 14 $C26F-$C273 before
   ResetVramAddrAndSplit_Done, bank 13 ThinkHeroType9/ThinkType13 islands, bank 15 $E2xx/$E5xx
   fragments SetObjFrameFromTable/SetObjFrameFromBank12A/B and StepXTowardPlayer with no classified
   caller) - candidates for the L-017/L-018 entry search.
5. Bank 13 speed tables $BB14/$BB23/$BB32/$BB41 and bank 9 $BCB4/$BCC1/$BCCE are consumed with banks
   12/13 resp. 8/9 by contract only; their table extents are not established.

## Remaining ranges
None for commentary of classified source.  1652 unknown ROM bytes remain unknown (classification work).

## Toolkit
No new toolkit issues found this phase (TK-001..TK-003 unchanged; analysis/toolkit-issues.md).
Workspace-local helpers changed: analysis/tools/commentate.py, analysis/tools/review_update.py.
