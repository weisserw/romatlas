# Round 4 commentary handoff

**Phase:** commentary, round 4.  **Input checkpoint:** pass-004 (maps/pass-004.json = maps/current.json =
analysis/state.json, sha256 23fd78f6...2be5, 983 regions).  Classification unchanged: 524304/524304 bytes, 0 unknown.
**Status:** complete.  Current-source readability is complete; L010's commentary part is applied.
**Verification:**
- Fresh `commentary.py verify`: byte_identical = true, game.asm sha256 18d186d6c7ec3041dd1e64493592c2efdf35f7a3b2e50503cadcd9d1fd4331c5
  (commentary/verification.json).
- Reading copy refreshed with `commentary.py read` (commentary/reading-after.asm).
- review.py rerun: 983/983 scaffold entries reviewed with source; 406 routine units + 39 named-table units (445).
- editorial_audit pending; audit not run (final acceptance only).

## Scope and carry-over
1. Map comparison: commentary/baseline.json was b9c0394c (pass-003); current is 23fd78f6 (pass-004) -> changed.
2. Entire round-3 commentary copied to analysis/round-3/commentary/ (diff -r identical before the re-prepare), generator
   snapshot to analysis/round-3/commentary-generator/.  Rounds 1-2 remain in analysis/round-1/ and analysis/round-2/.
3. `commentary.py prepare`: fresh baseline, byte-identical, 983 regions.
4. before/game.asm vs round 3: only 40 region provenance headers differ (Code Static -> Observed; the 16 partial regions
   stay Static).  No boundary, instruction or label change.  Regenerating with the unchanged notes reproduced the
   round-3 source except those 40 observed/static markers; verified byte-identical before any edit.
5. Generator: new analysis/commentary-generator/notes_r4.py, loaded last by notes.py (TEXT_RENAME applied after r2/r3).
   Rerun: `python3 gen.py && python3 review.py`, then verify/read.

## Changes
L010 (from round-3 redirect / pass-004):
- 16:$8290 LaunchPlayerMissile: confirmed guided missile (natural kill, MissileStockC 30->29, PlanesDowned 0->1); the
  caller spends the missile and plays launch sound $0A; below altitude 4 the launch counts as a crash (sound $18,
  SortieEnd $81, "CRASHED" debrief, TARGET VALUE 0); a flight-model crash uses SortieEnd 1.
- FlightControls: B requires a lock; main-loop polling on debounced Joy1Held drops short presses.
- 18:$8054 PauseScreen is the WSO screen ($2F): opens when a Select-alone press is released (20-frame hold worked);
  rows DEFENSES (FLARES) / navigation (BAIL OUT = NavDestination $FF) / MISSILES (MAVERICK).  "Abandon" wording replaced
  by bail-out in NavDestination, SelectState, PlayerStatusScreen (mode 9: search-and-rescue, NO POINTS AWARDED),
  Debrief_LandingScore, FlightNmi_EndFade and PauseScreen substeps.
- Debrief_PlanesDownedPic: block $A7D9 = aircraft-with-missile-trail picture (seen on screen).
- 17:$BCAD Debrief_SkillBonus -> **Debrief_TargetValue**: TARGET VALUE panel, 20000 at skill 0 = value of one kill.
- DropDecoy: "DEFENSES FLARES" supports the chaff/flares reading; branch comments added.

Concrete defects in previously reviewed material:
- 30:$DD41 ShootDownObject header said "the old name ShootDownObject was wrong" (rename artifact); now quotes DamageGroundTarget.
- 16:$832C AggressionCheck: returns decoy timer length X = (8 - Aggression) x 16 (old header did not say what it returns).
- Divide16, RotateVector, LoadPalette16, DrawTileBlock headers quoted raw zero-page addresses instead of the operand symbols.
- CyclePaletteRamp palette addresses corrected ($3F18 then $3F19-$3F1B).
- New table equates: MissileImageASprites (3:$BBE3), HexDigitChars (17:$B4DC), EngageRangeBySkill (31:$E9D3); the
  FlightNmi_LoadCockpit immediates now read #<CockpitImage / #>CockpitImage.

## Readability assessment
- All 406 routine entries named with headers; all branch/JSR/JMP operands symbolic; no numeric zero-page/work-RAM operands.
- Every data block has a role or boundary note.
- Round-3 optional polish done: the 18 routines of 25-29 instructions were reviewed; headers corrected/expanded and block
  comments added where the body has distinct steps (NumberToDigits, DropDecoy, InitSortieState, CycleWarningPalette,
  DrawGameModeText).  Exact remaining routines of 25+ instructions without inner comments (each header covers the whole
  body; deliberate): FadePaletteStep_B510, TileBufCellAddr, DrawAirScenery, DrawSparseTiles, RotateVector, PasswordToText,
  Divide16, DrawMissileVariantA, EngineSoundNoise, FlightNmi_LoadCockpit, DrawTileBlockRows, CyclePaletteRamp,
  DrawTileBlockAt, DestroyEnemy, CopyBlockToPpu, LoadPalette16, DrawTileBlock.
- Numeric ROM operands remain where table roles are only partly known (bank-15 text/sprite pointers $A0xx-$A3xx,
  bank-16 $9034/$9087/$9067/$9077/$919B-$919F, other bank-31 flight tables $E9xx, bank-3 descriptor tables $A3DD-$AC87).

## Remaining gaps / unresolved meanings (details: commentary/uncertainties.md)
- WSO row-to-caption pairing and which DecoySelect value is FLARES (pause_alt2 logged the wrong RAM range); sound $2C.
- "TARGET VALUE 0" on the crash debrief although the planes-downed section is skipped without kills: drawing step not traced.
- TARGET VALUE at skills 1-3 (2/4/6/8 x 10000 read statically); SortieEnd $81 vs 1 downstream difference.
- OBJ_FLAGS bit 7 dual meaning; missile image choice by ObjSlotFlags; clouds vs flak; landing-score terms; post-landing
  script; AltPalettes lighting; afterburner; TargetArrowOff reason; fuel-supply reading; HorizonViewTable byte 5.
- DmcSampleB runtime extent; callerless FadePaletteStep_B510 / Debrief_ShowNumber / SndCmd_Unlisted_CB25 reachability.
- Data formats of banks 5/7/16 blocks and generic banks 6, 14, 15, 19-25 (L003-L005); bank-25 fade palettes not split.
- Static-only code (10767 bytes) is a classification-provenance matter, not a readability gap.

## Questions for redirect
1. **Crash debrief TARGET VALUE 0**: which debrief step draws the TARGET VALUE panel when PlanesDowned = 0?  Bounded check:
   replay r3-a lowB to the debrief and break on writes of TargetValueText-derived tiles / Debrief_EventLine entries.
2. **WSO screen rows**: log WeaponSelect ($15), DecoySelect ($16), NavDestination ($013F) while stepping the WSO menu
   (pause_alt2 sampled $40-$4F by mistake) to pin each row's caption and the FLARES/MAVERICK values.
3. Optional: TARGET VALUE at skills 1-3 (screenshot after a kill) to confirm SkillValueTable 4/6/8.
4. Optional: natural letter-grid route for password/name entry (provenance only, from round-4 disassembly deferrals).

## Files
- Source commentary/source/game.asm; reading copy commentary/reading-after.asm; review commentary/review.json;
  records commentary/progress.md, commentary/uncertainties.md.
- Generator analysis/commentary-generator/ (notes_r4.py new; notes.py loads it).  Round-3 copy analysis/round-3/.
- analysis/leads.json: L010 gained the round-4 commentary attempt (pre-edit copy scratch/leads.before-r4c.json).

Toolkit: no toolkit issues found in this phase; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).
