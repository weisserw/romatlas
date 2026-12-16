# Round 1 commentary handoff

**Phase:** commentary, round 1.  **Input checkpoint:** pass-001 (maps/pass-001.json, map sha256
7e4beed1...588a; classification unchanged: 524304/524304 bytes, 0 unknown).
**Status:** complete at routine/label/data-structure level.  Every classified region has names
and comments.  The depth of block-level commentary is uneven; the gaps are listed below.
**Verification:** `commentary.py verify` gives byte_identical = true (commentary/verification.json).
The reading copy was refreshed with `commentary.py read` and is at commentary/reading-after.asm.
The editorial audit was not run; it is reserved for final acceptance.

## Scope covered
- commentary/ was prepared with the toolkit command `scripts/commentary.py prepare` (baseline
  verified).  The editable source is commentary/source/game.asm (a single file, about 27k lines).
- **Routines:** all 398 routine entries are named and have header comments.  No phase-1
  placeholders (Sub_XXXX / region_XXXX) remain.  The entries come from:
  - JSR/JMP targets
  - SoundCmdJumpTable, ScreenStateJumpTable, FlightNmiModeTable and the bank-17 debrief
    step table $A104
  - SetScreenContinuation / SetNmiHandler / LeaveScreenSystem immediates
  - NMI handler pointer immediates
- **Branch labels:** all 1605 branch/jump targets have local labels derived from the test
  that reaches them (`@not_05`, `@clear_40`, `@loop`, `@return`, ...).  Every branch, JSR
  and JMP operand is symbolic.
- **Cross-bank calls:** 83 cross-bank call sites carry `; bank N`.
- **Symbols:**
  - 125 RAM symbols, all PPU, APU and MMC3 registers, and 16 named ROM tables, all used in
    operands.
  - RAM whose role is unknown stays numeric.
- **Block comments:** inside FlightModel, UpdateEnemyAI, UpdateCombatObjects, FlightControls,
  ScreenNmi and MissionLoop.  The 84 ScreenSubstep dispatch chains of the menu code also get
  automatic "Substep n." markers.
- **Data regions:** all 95 have role/boundary notes.  Where the role is unclear, the note
  names the consuming routines found by absolute-address search, or says "no reader found".
- **CHR regions:** all 32 carry a CHR note.
- **review.json:** all 976 scaffold entries are status reviewed, with a summary and a source
  line.  It also has 399 routine units and 16 table units.  editorial_audit is still pending.
- **Generator:** analysis/commentary-generator/ holds gen.py plus the notes database
  (notes_b30.py, notes_b31.py, notes_banked.py) and review.py.
  - It regenerates the source from the frozen commentary/before/game.asm.
  - To revise names or comments, edit the notes and rerun `python3 gen.py` and then
    `python3 review.py` from that directory.  Then run verify and read.
  - Do not rerun it after hand-editing source/.

## Readability assessment
- **Complete:**
  - Fixed banks 30/31:
    - sound driver with the stream command format
    - PCM/DMC players
    - NMI and flight-NMI handler chain
    - MissionLoop, banking helpers, joypad, 3-D projection math, radar map, scoring and mission log
  - Bank 18 front end: title/intro, main menu, name and password entry, skill and mission
    select, briefing, take-off, pause screen, debriefing, awards, promotion, high score.
  - Bank 17 screen-system states and helpers.
  - FlightModel, UpdateEnemyAI, UpdateCombatObjects and FlightControls were read and given
    block comments.
- **Gaps (non-blocking, but worth an editorial pass):**
  - **Header-only routines.** These mid-size routines have a header comment but no
    block-level comments:
    - bank 1: UpdateHudValues (BDBE-BFDB), UpdateEnemyThreats (A6F9-A852), UpdateWeaponDisplay
      and its handlers (B1C5-B432), SpawnEnemy/InitEnemies (A5EE-A6F8)
    - bank 3: the whole renderer, $A000-$BF65
    - bank 5: the cut-scene NMI handlers, $A183-$A690
    - bank 17: PasswordEntryStep/NameEntryStep (B910-BBED) and ScreenState_DrawFrame (B6DB)
  - **Tentative bank-3/5 names.** Many bank 3 and bank 5 helper names come from data flow
    (reads/writes, callers) rather than full reading.  They are marked tentative in the
    headers.
  - **Numeric record fields.** Object and enemy record fields ($0421-$04EF) and several
    flight zero-page fields stay numeric.

## Examples
- `PlaySoundCmd` / `ParseChannelStream` documents the channel stream byte codes ($80-$87 envelope,
  $88 duration, $98, $A0 slide, $B0 duty, $B8/$C0/$C8 loops, $F0, $F8, $D0, $FF end).
- `ScreenNmi` / `RunScreenState` / `SetScreenContinuation` explain the NMI-driven menu
  architecture.  `ScreenIdleLoop` is the foreground mailbox (ScreenSoundRequest).
- `FlightModel` is commented phase by phase: edge auto-turn, roll and pitch, turn rate,
  stall, loop-over, airspeed and thrust, altitude/crash, movement and map scroll, fuel.

## Findings useful for redirect
- **Banks 6 and 14:** both are enemy-aircraft graphics/layout data, mapped at $8000 by
  SelectEnemyChr (3:$B1B9, table $B23E = 6,6,14,14,14,14).  This resolves the phase-1
  question "bank 14 resembles PCM".
- **Bank 30 $C000-$C34F:** this is the hardware DMC sample block used by StartDmcSound
  (30:$CA68; $4012 derived from A = $C0/$C1, lengths $2D/$20).  Exact sample boundaries are not
  established.
- **Bank 17 debrief step table $A104:** its 22 words include 16 bank-18 and 6 bank-17 code
  addresses.  Entries 0-1 ($AB40, $AC00) are not code starts and are never used, because
  substeps 0-1 are handled inline.
- **Bank 18 vector table at $8000-$800F:** three NMI/foreground entry pairs (boot, pause,
  post-sortie).  This resolves NMI pointer $800C.
- **Per-screen bank table $A265 (bank 17):** it lists banks 7, 19, 20, 21, 23 and 25 as
  nametable sources.  Music uses banks 20/21 through MapPcmBanks Y=$14.
- **Possible password exercise:** the password format (BuildPassword / PasswordScreen) is
  8 bytes, XOR checksum, scrambled with a key.  It could give a route to late-game states
  for L001.

## Unresolved meanings
See commentary/uncertainties.md:
- the pause options PauseOpt16 and Opt013F, and MenuToggle
- the $89 mode bits
- several flight and enemy fields
- whether RunCutsceneScript can run `jsr $800F` with bank 24 mapped
- the FlightNmiModeTable entry $A396 (bank unknown)
- the unreferenced bank-31 bytes $FADB-$FAFF and $FF5B-$FFF0
- data banks 0, 2 and 4, for which no bank selection was found

## Questions for redirect
1. **Bank 24 at $8000, then `jsr $800F` at $E2C5.** RunCutsceneScript ($E203) maps bank 24
   at $8000 when $89 bit 4 is set, and $E2C5 later calls $800F.  Is $AB always nonzero on
   that path?  Check with a trace of the landing/carrier sequence (L001 route).
2. **Data banks 0/2/4.** Find their consumers with a read-trace or a search for table-driven
   bank selects.  Candidates include the CHR/PRG tables used by SetDefaultBanks and the
   per-screen table $A265.
3. **Static-only code.** Confirm the static-only gap-root code now named:
   - Cutscene_ClimbStep / Cutscene_ClimbStep2 / Cutscene_Refresh (bank 5 $A000-$A0E4)
   - DrawObjectQuad (3:$A292)
   - SndCmd_Unlisted_CB25
   - InfoScreen_0C/0F/04/10 (18:$93B2-$93C1); no caller is known for these.
4. **Password as a shortcut.** Use the password decoder to construct states for promotion,
   ending and high ranks.  The format is fully specified in PasswordScreen/BuildPassword.

## Remaining work
None blocking for this phase.  For final editorial acceptance, do the block-level pass over the
routines listed under "Gaps", then run `commentary.py audit`.
Toolkit: no toolkit issues found in this phase (existing TK-001..003 unchanged).

## Part 2 (resume): naming and block-comment gaps

**Status:** complete for the gaps the coordinator listed.  **Verification:** fresh
`commentary.py verify` gives byte_identical = true (source sha256 81653845...).  The reading copy
was refreshed with `commentary.py read`.  review.py was rerun: 406 routine units, and all 976
scaffold entries are reviewed.  The audit was not run.

### What was completed
- **Generator.** gen.py now supports `ALIAS` (field+offset operands) and `CONST` (object-field
  immediates).  The new notes are in analysis/commentary-generator/notes_p2.py, which notes.py
  loads last.  A few existing notes texts were corrected.
- **Record fields.**
  - Object records: `OBJ_X/Z/SCRX/SCRY/VIEWX/VIEWZ/FLAGS/TIMER/RELOAD/SIZE/HEIGHT`.  They are
    used automatically in every `ldy #n` before `(ObjPtr),y` / `(MissileTargetPtr),y`.
  - Object slots $0421-$0480 = `ObjSlot*` (slot 0 = nearby map target, slots 1-5 = actors 0-4).
  - Actor records $04A2-$04F1 = `Actor*` (actors 0-1 aircraft, 2-3 enemy missiles, 4 the
    player's guided missile).
  - Other records are written `field+$10*n`.
  - Combat state $0481-$04A0 and $04F2 are named.  The upload loops use
    `ViewTileBuf-$90`-style operands.  $04A1 stays numeric.
- **Zero page.** About 60 flight/renderer names, for example:
  - PanelEvents, HorizonView, TerrainChrSet, Aggression, ActorIndex, SprWritePtr,
    TrackedObjPtr, WorkingEngines, MapTileInfo
  - the scratch words TmpW0-3 and VecX/VecZ
  - Still numeric: $35, $71, $79, $7E/$7F, $8C/$8D, $90, $94.
- **Block comments and renames.**
  - Bank 1: $A5EE-$A852 (SpawnEnemy, PlaceEnemy, LaunchThreat, ThreatCooldown);
    $B1C5-$B432 (UpdateThrottleMarker, UpdatePanelEvents with the PanelEventHandlers RTS
    table, PanelEvent_*, UpdateMapCursor); $BDBE-$BFDB (UpdateHudValues).
  - Bank 3, $A000-$BF65: the whole renderer was read.  Helpers were renamed from the actual
    code: tile plotting into ViewTileBuf, sprite emission, aspect frames, horizon slopes,
    gunsight and lock box, ProjectActors, DrawActorsByDistance.
  - Bank 5, $A183-$A690: Cutscene_Rearm is a subroutine, not an NMI.  Added
    CutsceneNmi_Upload1-4, Attributes, Palettes and ShowFrame, plus the EndScene_* handlers.
  - Bank 17: ScreenState_DrawFrame (B6DB), PasswordEntryStep / NameEntryStep (character
    grids) and CheckReservedName (B910-BBED).
  - Quick-scan additions: VectorToAngle, UpdateTargetArrow, FlightNmi_Main and
    RunCutsceneScript.
- **Meaning corrections (tentative where stated):**
  - A = gun: FireGun / CheckGunHits / GunHitTest / GunAmmo (940 rounds = $EB*4).
  - B = guided missile.
  - Start drops a decoy: DropDecoy.  DecoySelect replaces PauseOpt16.  Stocks $47-$49 and
    timers $77/$78 are matched against missile type bit 5 in UpdateEnemyAI.
  - $0500 is the 14x32 cockpit-window tile buffer.

### Readability assessment
- Every range the coordinator named now has block-level comments, and its record operands
  are symbolic.
- The quick scan found medium routines that are explained only by their header and have no
  inner block comments:
  - 31:$EAFB MulSinCos; 30:$C69E ParseChannelStream (its header documents the stream
    format); 31:$E588 DrawCockpitDigits
  - 18:$9C1A StepIntroScript; 30:$D9FA BuildRadarMapBuffer; 31:$EDB6 ComputeHeightOffset;
    31:$FC29 ScreenState_StreamNametable
  - 31:$F27B FlightNmi_SetupCockpit; 30:$DD6B TargetDestroyed; 18:$8403
    DrawMapMarkerSprites; 18:$9B6D StepSpriteScript
  - These are optional editorial polish, not blocking.
- Bank-18 menu screens rely on their headers plus the automatic "Substep n." markers.

### Remaining gaps / uncertainties (see commentary/uncertainties.md)
- Unresolved meanings: OBJ_FLAGS bit 7 (two meanings); why the missile image depends on
  ObjSlotFlags; air scenery as clouds vs flak; the landing-score terms; what the
  post-landing script shows; MenuToggle.

### Redirect questions
1. **Bank-5 binding of $A27E/$A396.**  These NMI pointers are now named in bank 5.  Confirm
   that bank 5 is mapped when FlightNmi_Frame installs them; a trace of the landing → refit
   path would do it.
2. **`jsr $800F` with bank 24 mapped.**  RunCutsceneScript reaches it only when the mission is
   over (tile type is not $0F and the primary target is destroyed).  A trace of a final
   landing with MapTileInfo bit 4 set would show whether bank 24 is still mapped at $8000.
3. **Decoy and gun interpretation.**  A bounded runtime check (press Start in flight and watch
   $47/$77) would confirm it.

## Part 3 (resume): remaining block comments and numeric RAM

**Status:** complete for every gap the coordinator listed, plus a scan pass.
**Verification:**
- A fresh `commentary.py verify` gives byte_identical = true (game.asm sha256 328b7d8d...).
- The reading copy was refreshed with `commentary.py read` (commentary/reading-after.asm).
- review.py was rerun: 406 routine units, all 976 entries reviewed, 0 without source.
- The audit was not run.

### What was done
- **Generator.** The new notes are in analysis/commentary-generator/notes_p3.py, which notes.py
  loads last.  Two scratch listing helpers were added: labpc.py and byname.py.
- **Block comments for the 11 listed routines:**
  - MulSinCos.  The header is corrected: TmpW2*cos + TmpW3*sin, each /256.
  - ParseChannelStream.  The command table is corrected: $88 = rest, $B8/$C0 loop
    start/repeat semantics, $F8/$D0 = length-counter halt/load, $F0 = release point.
  - DrawCockpitDigits.  It now has a full HudDigits layout map.  The copy loop's operand is
    now `HudDigits+29-$FC,x` (it was the misleading OamBufB+33).
  - StepIntroScript and StepSpriteScript.
  - BuildRadarMapBuffer.  The marker it places is the target marker, not "you are here".
  - ComputeHeightOffset.  It contains an original quirk: the +$0C adds only its carry.
  - ScreenState_StreamNametable, FlightNmi_SetupCockpit, TargetDestroyed and
    DrawMapMarkerSprites.
- **Numeric RAM, now all named:**
  - $35 AltPalettes, $71 AfterburnerDelay, $79 SelectState
  - $7D/$7E/$7F StartLatch / Pad2StartLatch / Pad2SelectLatch
  - $8C NmiModeBusy, $8D NmiFrameHold, $90 SinglePad, $94 EnemyDxLo, $04A1 TargetArrowOff
  - Other frequent operands named from the scan:
    - $B8, $BB StatusScreenMode, $BC/$BD SprCopyLen/SprCopyDest
    - $0109 ScreenStepCount, $010D PlayerDecorations, $010F PasswordFlags, $0113 PasswordFlag
    - $0134-$0139 AnimSpr*, $013A-$013C ScrPal*, $016B DebriefCounter, $016C SortieScore,
      $016E DebriefNumber
    - $0176/$0177/$017B/$017C *EventIdx, $017F GroundKills
    - $0600 EventList, $0620/$0640 EventCellZ/X
    - $0660-$0667 DebriefBlk*, $0668 DebriefLineBuf
    - $04F5 HiScoreRank, $04F8 HiScoreName
  - A regex scan finds no numeric zero-page or $0000-$07FF operands left in any instruction.
- **Scan pass.**  Routines with 40 or more instructions and no inner comment also got block
  comments:
  - CheckGunHits, ProjectToScreen, ComputeDepthRatio, ComputeObjectScale and FlightNmi_Frame
  - PostSortieInit, ReadMapTileUnderPlayer, ScaleDeltaVector and ChannelEnvelopeStep
  - SelectAircraftFrame, PlotTileList, SpriteEntryOffsetRest and HorizonSlopeB/C/D
  - RunBriefingScript, CheckLandingStart, FlightNmi_SwapView, Reset and FlightNmi_Restart
  - UpdateSoundChannels, DrawMapTiles, Debrief_Promotion and ScreenState_LoadPalettes
  - PauseScreen, PlayerStatusScreen and LogMissionEvent
  - FlightNmi_StartSortie, BuildPassword and DrawHudStatusTiles
- **Headers rewritten** where they were wrong or vague: CheckLandingStart, ScaleDeltaVector,
  ReadMapTileUnderPlayer, ComputeDepthRatio, ChannelEnvelopeStep, RunBriefingScript (the
  sortie-start scene; the name is kept), PlayerStatusScreen, FlightNmi_StartSortie and
  DrawHudStatusTiles.
- The new tentative readings were added to commentary/uncertainties.md under "Part 3 additions".

### Readability assessment
Current-source readability is complete at the standard set for this phase:
- Every routine is named.
- Every RAM operand is symbolic.
- Every routine of 60 or more instructions has block comments, except the bank-17/18 menu
  screens.  Those have a header plus the automatic "Substep n." markers at each state.

Exact remaining (optional polish, not blocking), 42 routines of 40 or more instructions that
have a header but no inner block comment:
- Menu screens, which have Substep markers:
  - PasswordScreen, MainMenuScreen, AwardsScreen, ScoreRankScreen, MissionSelectScreen
  - TakeoffScreen, IntroFlyby, NameEntryScreen, TitleScreen, RecordHighScore (substeps 3+)
  - SkillSelectScreen, InfoScreen_10, PromotionScreen, IntroLogo1/2, DebriefScreen
  - BriefingScreen and HighScoreScreen
- Routines of 40-53 instructions:
  - DrawBlockDescriptor, SortieResultAnim, ScatterObjects, DrawFlakBurst, RespawnScenery
  - EndScene_PaletteCycle, DrawMissileVariantB, DrawAttitudeIndicator, ObjectInGunsight
  - DrawLandingGuide, SetStartPosition, ScreenPaletteHook, ResetFlightVars, ReadJoypads
  - Debrief_NextEvent, InitCombatState, DemoAndAutopilotStep, CycleWarningPalette
  - UpdateCockpitIndicators, CutsceneStep, UpdateMapCursor, CheckNewDecoration
  - InitFlightCamera and FlightNmi_DrawMapFrame

Unresolved meanings are listed in commentary/uncertainties.md, including the Part-2 items.
The redirect questions from Part 2 still stand.
Toolkit: no new toolkit issues.
