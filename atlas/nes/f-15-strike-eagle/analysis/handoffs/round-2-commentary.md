# Round 2 commentary handoff

**Phase:** commentary, round 2.  **Input checkpoint:** pass-002 (maps/pass-002.json = maps/current.json,
map sha256 dc2c3f54...4557, 983 regions).  Classification is unchanged: 524304/524304 bytes, 0 unknown.
**Status:** complete.  Current-source readability is complete at the round-1 standard, and the remaining
round-1 backlog has been cleared (see the readability assessment).
**Verification:**
- A fresh `commentary.py verify` gives byte_identical = true (game.asm sha256 c89b13e5...bbc; see
  commentary/verification.json).
- The reading copy was refreshed with `commentary.py read` (commentary/reading-after.asm).
- review.py was rerun: 983/983 scaffold entries are reviewed, there are 406 routine units and 437 units in
  total, and no entry lacks a source.
- editorial_audit is still pending.  The audit was not run.

## Scope and carry-over method
1. **Map comparison.** commentary/baseline.json had sha256 7e4beed1 (pass-001), but current.json is
   dc2c3f54 (pass-002).  The map had changed.
2. **Round-1 copy preserved.** The entire previous commentary directory was moved to
   analysis/round-1/commentary/.  It keeps source, before, review, progress, uncertainties and the reading
   copies.  A snapshot of the generator was copied to analysis/round-1/commentary-generator/.  This is the
   only prior copy, and it is kept untouched.
3. **Fresh baseline.** `scripts/commentary.py prepare` was run, and the baseline verified byte-identical
   (983 regions).
4. **Carry-over.**
   - The new before/game.asm differs from round 1 only in three ways: region headers (provenance), the new
     data labels, and the data splits.  No code boundary or instruction changed.
   - analysis/commentary-generator (gen.py plus the notes) was rerun against the new baseline.
   - Notes are keyed by (bank, CPU address).  Data notes are keyed by physical start offset.  So every
     round-1 name, comment and label carried over unchanged.
   - The "observed"/"static-only" markers follow the pass-002 provenance automatically.
   - Records that had to be revised were the L008 routines and the split or relabelled data regions.  The
     first part of each split region had inherited the whole-block note, so those notes were rewritten.
5. **Generator changes.**
   - New notes file notes_r2.py, loaded last.  It also provides TEXT_RENAME, which notes.py applies to
     every text field.
   - gen.py now writes `#<Name/#>Name` for ldx/ldy continuation pairs and for lda/sta NMI-handler installs
     whose target is a routine entry.
   - New OPERAND overrides.
   - Data labels inside `.reloc` data blocks resolve to physical offsets, not CPU addresses.  Tables used
     in operands therefore get CPU-address equates (DATA entries).

## Changes this round
**L008 corrections:**
- 18:$89C1 is now **PilotCodeScreen**.  The header documents:
  - the layout 7 banner shared with name entry and save-code entry;
  - BuildPassword and PasswordToText;
  - "YOUR PILOT CODE / WRITE IT DOWN".
  NextTurnOrGameOver now refers to it.
- 18:$93B2/$93B7/$93BC/$93C1 are now **OptionsRedraw_Mode1/_Mode2/_Mode3/_Saved**.
  - They are installed by DrawGameModeText (17:$BBEE) per GameMode, and are now written as symbolic
    `#<`/`#>` operands.
  - They were observed naturally.
  - The common code is documented: the mode texts $A290-$A2C3 and the music row $A2D1/$A2DD.
- **RunCutsceneScript:** `jsr Front_RunPostSortie` runs with bank 18, which FlightNmi_Frame remaps.  The
  stale "bank 24 may still be mapped" comment was removed.
- **Bank 5 handlers:**
  - CutsceneNmi_Upload1 and EndScene_Setup now record their bank-5 contexts as observed.
  - The fixed-bank installs at 31:$F3C1/$F3EF are now symbolic.
- **EndScene_\*:** the header states that this is the end-of-sortie scene, not a game ending, and that no
  separate ending exists.
- **Decoy and gun:** the tentative wording was removed.  FlightControls, the DecoySelect RAM comment and
  the UpdateEnemyAI missile-hit note now record the runtime confirmation.

**Concrete defects fixed in reviewed material:**
- **$013F renamed to NavDestination.**  The round-1 UpdateTargetArrow note and RAM comment had the
  0/nonzero cases reversed.  The code shows nonzero = target and 0 = home base.
- **$0112 renamed to MusicOn** (was MenuToggle).  The bank-15 row text reads "MUSIC ON"/"MUSIC OFF", and
  the variable gates the combat music in UpdateCombatObjects.  This resolves a round-1 open meaning.
- **ScramblePassword:** the key length is JumpPtr+1, and all 8 bytes are XORed.
- **DrawGameModeText:** the round-1 header described a $BC9D descriptor.  The routine actually installs
  the redraw continuation.
- **SndCmd_0C_Sq2 renamed to SndCmd_0C_DmcB.**  It plays DMC sample B, not a square-2 stream.
- **SetFixedTextDest/DrawFixedText renamed to DrawFixedTextNtA/NtB.**  Each draws a vertical tile column
  into one of the two nametables.
- **InitFlightCamera renamed to InitSortieState.**  The old header mentioned "theaters 3 and 6"; it is
  actually GameMode 3/6 (SinglePad).
- **Palette-ramp operands** $EF57/$EF6F/$EF8B/$EF9F/$EFAB are bases indexed with X = $FD-$FF.  They are
  now written PaletteData+n-$FD, and the false "ramps at $EF57-$EFAB" note was removed.
- **ViewTileBuf-$D0,y** replaces a misleading ObjSlotHeight+1,y alias in FlightNmi_DrawMapFrame.

**L007 data notes, now with consumers:**
- HorizonArtBank0/2/4 (bank notes)
- HorizonViewTable (record layout; byte 4 is read by FlightNmi_SwapView; byte 5 has no reader)
- HighScoreCredits (8 x 32-byte records, cycled by HighScoreScreen substep 7+)
- RankNamePtrs/RankNames
- PasswordKeyA "Ray" / PasswordKeyB "White"
- FixedTextA-D: tile columns used by TakeoffScreen script frames $10-$14
- PromotedText/DemotedText
- DmcSampleA/B: overlapping; computed, not runtime-verified
- the fill and residue blocks

Six code-bank data blocks that still said "no direct absolute read" now have role notes:
- 1:$BFDC tail
- 5:$A691 end-scene backdrop image
- 5:$AAE4 cut-scene script data
- 7:$8000 and 7:$AD17 screen and award data
- 16:$833C mission maps

## Readability assessment
- Every routine entry (406) is named and has a header.  Every branch, JSR and JMP operand is symbolic.
- There are no numeric zero-page or work-RAM operands (unchanged from round 1).
- Every data block has a role or boundary note.  No "No direct absolute read" fallback remains.
- **Round-1 backlog cleared.** All 42 routines of 40 or more instructions that were header-only now have
  block comments:
  - DrawBlockDescriptor
  - SortieResultAnim, ScatterObjects, DrawFlakBurst, RespawnScenery, FlightNmi_CrashFade
  - EndScene_PaletteCycle, DrawMissileVariantB, DrawAttitudeIndicator, ObjectInGunsight
  - DrawLandingGuide, SetStartPosition, ScreenPaletteHook, ResetFlightVars
  - Debrief_NextEvent, InitCombatState, DemoAndAutopilotStep, UpdateCockpitIndicators
  - CutsceneStep, UpdateMapCursor, CheckNewDecoration, FlightNmi_DrawMapFrame
  - Debrief_EventLine, IntroLogo2
  - per-substep comments in PasswordScreen, MainMenuScreen, AwardsScreen, ScoreRankScreen,
    MissionSelectScreen, TakeoffScreen, IntroFlyby, NameEntryScreen, TitleScreen, SkillSelectScreen,
    IntroLogo1, DebriefScreen and BriefingScreen
  - header-level substep documentation for OptionsRedraw_Saved, PilotCodeScreen and HighScoreScreen
- **Exact remaining (optional editorial polish; header-only, explained by their headers):** these
  routines of 30-39 instructions have no inner block comments.
  - SelectTargetSpriteGraphics, LaunchPlayerMissile, Cutscene_DrawSprites, SndCmd_14_PcmRotate, GunHitTest
  - DrawRadarMap, DrawLockBox, StreamNote, PromotionPaletteStep, MissionSelectRedraw
  - SelectTargetTileGraphics, PositionSprite0, EmitObjectSprite, CopyPilotNameAndRank,
    SelectAirSceneryGraphics
  - EndScene_TextStep, DrawRankInsignia, DrawOutOfRangeBox, Cutscene_Takeoff, ScreenState_Bank7Block
  - LoadTargetCoords, FlightNmi_SplitScreen, FlightNmi_EndFade, CutsceneLoadObject,
    SelectSceneryTileGraphics
  - NextTurnOrGameOver, Debrief_LandingScore, ResetObjectTiles, PlotObjectTiles, FireGun
  - DrawTextString, DrawGameModeText, Debrief_SortieScore, ObjectAnimStep, DrawTargetSprites
  - The CycleWarningPalette and InitSortieState headers cover their whole bodies.
- **Numeric ROM operands remain** where the table role is only partly known.  Examples:
  - bank-15 text and sprite pointers $A0xx-$A3xx
  - bank-16 $9034/$9087
  - bank-31 flight tables $E9xx
  Their consumers are explained in comments.

## Remaining gaps and unresolved meanings
Details are in commentary/uncertainties.md.  The items are:
- OBJ_FLAGS bit 7 (two meanings)
- the missile image choice by ObjSlotFlags
- clouds vs flak
- the landing-score terms
- what the post-landing script shows
- AltPalettes lighting
- the afterburner reading
- the reason for TargetArrowOff
- the fuel-supply reading
- what the FixedText column depicts
- the displayed score unit
- the Debrief_ShowScore/ShowBonus texts
- HorizonViewTable byte 5
- the formats of the bank 5/7/16 data blocks and of the generic banks 6, 14, 15, 19-25 (L003-L005)

## Questions for redirect
1. **DMC extents (L007).**  Trace $4012/$4013 writes after sound commands $1A and $0C.  This would confirm
   DmcSampleA $C000+721 and DmcSampleB $C140+513.
2. **Horizon bank 4.**  Do a read trace during a roll that selects HorizonViewTable records 14-22.  Bank 4
   is not yet runtime-confirmed.
3. **FixedText column.**  Take a screenshot of TakeoffScreen at script frames $10-$14 to see what the
   shrinking column depicts, then name the records accordingly.
4. **Score unit.**  Check whether the "0000" appended after the four score digits matches the on-screen
   score.  The redirect screenshots of the sortie score would show this.
5. **Callerless code.**  17:$B462 PromotionPaletteStep, 17:$BE6B Debrief_ShowNumber and 30:$CB25
   SndCmd_Unlisted_CB25 have no caller.  No further method is suggested short of a state sweep.

## Files
- Source: commentary/source/game.asm.  Reading copy: commentary/reading-after.asm.
- Review: commentary/review.json.
- Records: commentary/progress.md and commentary/uncertainties.md.
- Generator: analysis/commentary-generator/ (gen.py, notes*.py, notes_r2.py, review.py).
  - To revise, edit the notes, then run `python3 gen.py && python3 review.py` from that directory, then
    verify and read.
  - Do not hand-edit source/ if the generator will be rerun.
- Scratch helpers: scratch/commentary-r2/ (gaps.py, show.py, cols.sh) and a pre-edit copy of
  leads.json.
- analysis/leads.json: L008 is marked verified, with a round-2 commentary attempt.  L007 also gained a
  commentary attempt.
- Round-1 copy: analysis/round-1/.

Toolkit: no toolkit issues found in this phase.  TK-001 to TK-004 are unchanged; see
analysis/toolkit-issues.md.
