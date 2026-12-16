# Round 3 commentary handoff

**Phase:** commentary, round 3.  **Input checkpoint:** pass-003 (maps/pass-003.json = maps/current.json =
analysis/state.json, sha256 b9c0394c...ec45, 983 regions).  Classification unchanged: 524304/524304 bytes, 0 unknown.
**Status:** complete.  Current-source readability is complete; L009's commentary part is applied.
**Verification:**
- Fresh `commentary.py verify`: byte_identical = true, game.asm sha256 4d4bbb98120854863a5b19800a5fe8d5313019af1728f152faa68b9cd3be785b
  (commentary/verification.json).
- Reading copy refreshed with `commentary.py read` (commentary/reading-after.asm).
- review.py rerun: 983/983 scaffold entries reviewed with source, 406 routine units + 36 named-table units (442).
- editorial_audit pending; audit not run (final acceptance only).

## Scope and carry-over
1. Map comparison: commentary/baseline.json was dc2c3f54 (pass-002); current is b9c0394c (pass-003) -> changed.
2. Entire round-2 commentary moved to analysis/round-2/commentary/ (source, before, review, progress, uncertainties,
   reading copies); generator snapshot copied to analysis/round-2/commentary-generator/.  Only prior copy, untouched.
   Round 1 remains in analysis/round-1/.
3. `commentary.py prepare`: fresh baseline, byte-identical, 983 regions.
4. before/game.asm vs round 2: only region provenance headers (7 code regions + DmcSampleA now Observed) and
   mapping.json evidence/confidence differ.  No boundary, instruction or label change, so every round-2 name/comment
   carried over unchanged by regenerating (notes keyed by bank+CPU address / physical start).  Observed/static
   markers follow pass-003 automatically.  The carried edits were re-verified byte-identical.
5. Generator: new analysis/commentary-generator/notes_r3.py loaded last (TEXT_RENAME applied after notes_r2's; "~"
   inside a word protects an old name quoted in prose); gen.py drops map labels in notes_r3.DROP_LABEL
   (FixedTextA-D, superseded by the LadderColumn equates).  Rerun: `python3 gen.py && python3 review.py`, then verify/read.

## Changes
L009 (from round-2 redirect / pass-003):
- 17:$B462 PromotionPaletteStep -> **FadePaletteStep_B510**: header says the six palettes are bank 25 $B510-$B56F
  (LoadBgPaletteFrom25 / ScreenState 7; in bank 17 those addresses are BuildPassword), describes the backdrop ramp
  $0F,$02,$03,$13,$22,$31, no caller, probable leftover.  Bank-25 note describes fade palettes $B3C0-$B56F.
- Debrief_ShowNumber (17:$BE6B) and SndCmd_Unlisted_CB25 (30:$CB25): vestigial notes (absent from step table $A104,
  DebriefNumber never written; sole reference to orphan stream $D335-$D33E).
- Take-off: FixedTextA-D -> **LadderColumn5/4/3/2** (boarding ladder retracting, script frames $10-$14, canopy at $15),
  ScreenState_Text8..C -> ScreenState_Ladder5/4/3/2/LadderGone, DrawFixedTextNtA/NtB -> DrawTileColumnNtA/NtB.
  TakeoffScreen header and substep 3 say a held A/B/Select/Start (Joy1Held & $F0) skips the animation.
- Displayed score = stored x 10000: Score RAM note, cockpit 31:$E746, ScoreRankScreen substep 4, Debrief_EventLine
  zero suffix (17:$BEC8).  The old "units of 1000, tentative" note was wrong.
- HorizonArtBank4: records 9, 10, 14-16, 20-22; bank-4 reads traced (r2-a).
- DmcSampleA / StartDmcSound: runtime-confirmed 721 reads $C000-$C2D0; DmcSampleB computed only.
- Bank-1 PanelEvent_WeaponR/DecoyA/DecoyB/None2 headers name their PanelEventHandlers request bits.

Concrete defects in previously reviewed material:
- $017F GroundKills -> **PlanesDowned**, 30:$DD41 DamageGroundTarget -> **ShootDownObject**: callers are gun kills of
  enemy aircraft (slots 1-2) and player-missile hits on non-map-target objects; the debrief caption reads "PLANES DOWNED".
- 17:$BC36/$BC6E Debrief_ShowScore/ShowBonus ("text not identified") -> **Debrief_PlanesDownedPic/Line**.
  New caption equates: TargetValueText (17:$A070, previously called an "icon table"), PlanesDownedText ($BC9D),
  LandingScoreText ($BD18), SortieScoreText ($BD75), SkillValueTable ($BCC7 = 2/4/6/8).
- Debrief_LandingScore only displays LandingScore (old header: "adds the landing bonus"); an abandoned sortie
  restores Score.  Debrief_SortieScore, Debrief_SkillBonus and DebriefScreen headers rewritten.
- 30:$DF17 MissileSpriteFrames -> **GunTracerFrames** (only reader FireGun, indexed by GunAnimTimer).
- 31:$E165 ResetObjectTiles -> **RollSceneryKind**: stores are OBJ_FLAGS/OBJ_HEIGHT (air object at height $09C4 vs
  ground type 0-3), not tile/attribute words; operands now #OBJ_FLAGS.
- FlightNmi_EndFade header: stale $013F/$D4BC/$D4CC replaced; CutsceneLoadObject header documents the (mode, count)
  skip/copy/end format.

## Readability assessment
- All 406 routine entries named with headers; all branch/JSR/JMP operands symbolic; no numeric zero-page/work-RAM operands.
- Every data block has a role or boundary note.
- Round-2 optional polish done: block comments added to the 30-39 instruction header-only routines (SelectTargetSpriteGraphics,
  LaunchPlayerMissile, Cutscene_DrawSprites, SndCmd_14_PcmRotate, GunHitTest, DrawRadarMap, DrawLockBox, StreamNote,
  MissionSelectRedraw, SelectTargetTileGraphics, PositionSprite0, EmitObjectSprite, CopyPilotNameAndRank,
  SelectAirSceneryGraphics, EndScene_TextStep, DrawRankInsignia, DrawOutOfRangeBox, Cutscene_Takeoff,
  ScreenState_Bank7Block, LoadTargetCoords, FlightNmi_SplitScreen, FlightNmi_EndFade, CutsceneLoadObject,
  SelectSceneryTileGraphics, NextTurnOrGameOver, Debrief_LandingScore, RollSceneryKind, PlotObjectTiles, FireGun,
  DrawTextString, Debrief_SortieScore, ObjectAnimStep, DrawTargetSprites).
- Exact remaining header-only routines of 30+ instructions (headers cover the whole body; deliberate): FadePaletteStep_B510,
  DrawGameModeText, InitSortieState, CycleWarningPalette; PilotCodeScreen, HighScoreScreen and OptionsRedraw_Saved have
  substep documentation in their headers.  18 routines of 25-29 instructions are header-only (optional polish):
  TileBufCellAddr DrawAirScenery DrawMissileVariantA DrawSparseTiles DropDecoy PasswordToText NumberToDigits EngineSoundNoise Divide16 DestroyEnemy CopyBlockToPpu CyclePaletteRamp RotateVector LoadPalette16 FlightNmi_LoadCockpit DrawTileBlockAt DrawTileBlock DrawTileBlockRows .
- Numeric ROM operands remain where table roles are only partly known (bank-15 text/sprite pointers $A0xx-$A3xx,
  bank-16 $9034/$9087/$9067/$9077/$919B-$919F, bank-31 flight tables $E9xx, bank-3 descriptor tables $A3DD-$AC87).

## Remaining gaps / unresolved meanings (details: commentary/uncertainties.md)
- OBJ_FLAGS bit 7 dual meaning; missile image choice by ObjSlotFlags; clouds vs flak; landing-score terms; post-landing script;
  AltPalettes lighting; afterburner; TargetArrowOff reason; fuel-supply reading; HorizonViewTable byte 5.
- Debrief_PlanesDownedPic block $A7D9 not seen on screen; Debrief_SkillBonus "skill bonus" reading tentative.
- LaunchPlayerMissile (16:$8290): below altitude 4 it sets SortieEnd $81 instead of creating the object; the missile name is
  a round-1 interpretation.
- DmcSampleB runtime extent; callerless FadePaletteStep_B510 / Debrief_ShowNumber / SndCmd_Unlisted_CB25 reachability.
- Data formats of banks 5/7/16 blocks and generic banks 6, 14, 15, 19-25 (L003-L005).

## Questions for redirect
1. **LaunchPlayerMissile (16:$8290)**: what does creating actor +$40 at the player position mean, and why does altitude < 4
   end the sortie (SortieEnd $81, sound $18)?  Bounded check: trace callers of $8290 during a missile launch and a low-altitude
   launch attempt; compare with the ejection/crash paths.
2. **Debrief_PlanesDownedPic**: screenshot the debrief after downing an aircraft to see block $A7D9 and the "PLANES DOWNED" line
   (also confirms PlanesDowned counts gun and missile kills).
3. **Debrief_SkillBonus**: screenshot the "TARGET VALUE" line at each skill level to confirm the 2/4/6/8 (x10000) reading.
4. Optional: split bank 25 fade palettes $B3C0-$B56F out of the generic bank-25 block (semantic refinement only).

## Files
- Source commentary/source/game.asm; reading copy commentary/reading-after.asm; review commentary/review.json;
  records commentary/progress.md, commentary/uncertainties.md.
- Generator analysis/commentary-generator/ (notes_r3.py new; gen.py DROP_LABEL change).  Round-2 copy analysis/round-2/.
- analysis/leads.json: L009 gained the round-3 commentary attempt (pre-edit copy scratch/leads.before-r3c.json).

Toolkit: no toolkit issues found in this phase; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).
