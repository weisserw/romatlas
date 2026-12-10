# Commentary progress

## Round 1 commentary pass (2026-12-09, baseline pass-001)

Prepared with `commentary.py prepare` from maps/current.json (= pass-001,
map sha256 7e4beed1...588a), baseline verified byte-identical.

### Scope covered
All classified source in `source/game.asm` (849 code regions, 95 data regions,
32 CHR image regions):
- Every routine entry (398: JSR/JMP targets, jump-table and continuation targets,
  NMI handler pointers, vectors) has a descriptive name and a header comment.
  No `Sub_XXXX` placeholders remain.
- 1605 branch/jump targets have symbolic local labels (`@loop`, `@not_05`,
  `@clear_40`, `@return`, ...; derived from the controlling test).  All branch/JSR/JMP
  operands are symbolic.  Cross-bank calls are bound to a bank by the preceding
  bank selection, a unique code start at the target, a manual binding
  (MissionLoop, cut-scene players) or, for bank-18 calls into $A000-$BFFF, the
  screen-system bank 17; such operands carry a `; bank N` comment.
- 125 RAM variables, all PPU/APU/MMC3 registers and 16 ROM tables are named
  and used in operands; RAM whose role is unknown stays numeric.
- Block comments inside the large routines (FlightModel, UpdateEnemyAI,
  UpdateCombatObjects, FlightControls, ScreenNmi, MissionLoop) and automatic
  "Substep n." markers in the 84 ScreenSubstep dispatch chains of the menu code.
- Every data region has a boundary/role note: format where known (sound command
  table, score table, palettes, cockpit image, DMC sample block, PCM banks,
  screen data banks, enemy graphics banks 6/14), otherwise the consuming
  routines found by absolute-address search, or an explicit "no reader found".
- Phase-1 observed/static-only provenance is kept as one-line markers inside
  routines (`; -- static-only (not observed) from here; physical a..b --`).
- review.json: all 976 scaffold entries reviewed with summary and source line;
  399 routine units and 16 table units added.  editorial_audit left pending.

### Method
Source is generated from the frozen `before/game.asm` by
analysis/commentary-generator/gen.py plus the notes database
(notes_b30.py, notes_b31.py, notes_banked.py); review.py fills review.json.
Edits should go into the notes files and be regenerated (or the source edited by
hand afterwards, after which the generator must not be rerun).

### Verification
`commentary.py verify`: byte_identical = true (see verification.json).
Reading copy refreshed with `commentary.py read` (reading-after.asm).

### Depth
Fixed banks 30/31, bank 18 (front end) and bank 17 were read instruction by
instruction or block by block.  Banks 1, 3, 5, 16 and 7 were documented from
data-flow summaries plus targeted reading of the largest routines; their
smaller helpers have tentative names noted as such.  See uncertainties.md.


## Round 1 commentary, part 2
Scope: block-level commentary for the routines left header-only in part 1, record
field symbols and flight zero-page names, plus a quick scan of the remaining source.
- Bank 1: SpawnEnemy/PlaceEnemy (was InitEnemies), LaunchThreat (was
  UpdateEnemyThreats; falls through into ThreatCooldown, was GetAggression),
  UpdateThrottleMarker + UpdatePanelEvents + PanelEvent_* handlers + UpdateMapCursor
  (was UpdateWeaponDisplay/WeaponDisplay_*; handler table PanelEventHandlers $B3D5),
  UpdateHudValues, UpdateEnemyDelay (was CheckRunwayApproach).
- Bank 3 renderer $A000-$BF65 read and renamed (tile plotting into ViewTileBuf vs
  sprite emission, aspect selection, horizon slopes, gunsight/lock box, actor
  projection and nearest-first drawing).
- Bank 5 $A183-$A690: Cutscene_Rearm (not an NMI), CutsceneNmi_Upload1-4,
  CutsceneNmi_Attributes/Palettes/ShowFrame, EndScene_* (new entries $A27E, $A37A,
  $A396 from the NMI pointer immediates).
- Bank 17: ScreenState_DrawFrame, PasswordEntryStep/NameEntryStep (character grids),
  CheckReservedName (was StoreEnteredChar).
- Renamed for accuracy: FireGun/CheckGunHits/GunHitTest (were *Missile*), GunAmmo,
  DecoySelect, DropDecoy (was SelectWeapon).
- Symbols: OBJ_* field constants used in `ldy #` before (ObjPtr),Y; ObjSlot* and
  Actor* fields with `field+$10*n` aliases; ~90 more zero-page/work RAM names.
- Quick scan additions: VectorToAngle, UpdateTargetArrow, FlightNmi_Main,
  RunCutsceneScript block comments.
- Generator: gen.py gained ALIAS/CONST support; new notes file notes_p2.py.
Verification: `commentary.py verify` byte_identical = true; reading copy refreshed.


## Round 2 commentary (2026-12-09, baseline pass-002)

The phase-1 map changed (pass-002, map sha256 dc2c3f54...4557; 983 regions).  The whole
round-1 commentary directory was moved to analysis/round-1/commentary/ (with a copy of the
generator in analysis/round-1/commentary-generator/), then `commentary.py prepare` made a
fresh verified baseline from maps/current.json.  The round-1 progress text above is
carried over unchanged.

Carry-over: the source is regenerated from the new before/game.asm by
analysis/commentary-generator (gen.py + notes, new notes_r2.py loaded last).  Notes are keyed
by (bank, CPU address) and data notes by physical start offset, so names/comments carried
to identical code (no code boundary changed in pass-002).  Only the split/relabelled data
regions and the L008 routines needed new notes; observed/static markers follow the new
provenance automatically.

Changes:
- Names: PilotCodeScreen (was PromotionScreen, 18:$89C1); OptionsRedraw_Mode1/_Mode2/_Mode3/
  _Saved (were InfoScreen_*, 18:$93B2-$93C1); SndCmd_0C_DmcB (was SndCmd_0C_Sq2);
  DrawFixedTextNtA/NtB (were SetFixedTextDest/DrawFixedText); InitSortieState (was
  InitFlightCamera); NavDestination (was Opt013F); MusicOn (was MenuToggle).
- Corrected: UpdateTargetArrow zero/nonzero destination; ScramblePassword key length;
  DrawGameModeText (installs the redraw continuation); palette-ramp operands now
  PaletteData+n-$FD; HorizonView comments use HorizonViewTable.
- Redirect facts in source: bank-18 mapping for jsr $800F; bank 5 for $A27E/$A396; decoy and
  gun confirmed; end-of-sortie scene is not a game ending; credits/rank names/password keys/
  promotion texts/DMC samples/horizon banks described at their data blocks with consumers.
- Symbolic operands: 89 `#<Name/#>Name` immediates (continuation and NMI-handler installs,
  password keys, FixedText columns, promotion texts, credits); data equates for the new
  tables (data labels inside .reloc blocks carry physical, not CPU, values).
- Block comments for all 42 routines of 40+ instructions listed as header-only in round 1
  (including per-substep comments for the 16 bank-18 menu screens); notes for the six code-
  bank data blocks that still said "no direct absolute read".
Verification: `commentary.py verify` byte_identical = true; reading copy refreshed;
review.py rerun (983/983 entries reviewed, 406 routine units, 437 units in total).
Remaining: see analysis/handoffs/round-2-commentary.md and uncertainties.md.


## Round 3 commentary (2026-12-09, baseline pass-003)

The phase-1 map changed again (pass-003, map sha256 b9c0394c...ec45; 983 regions).  pass-003
changed only provenance, confidence and evidence text: no boundary, byte kind or label changed.
The whole round-2 commentary directory was moved to analysis/round-2/commentary/ (generator
snapshot in analysis/round-2/commentary-generator/), then `commentary.py prepare` made a fresh
verified baseline.  The round-1/round-2 text above is carried over unchanged.

Carry-over: the source is regenerated by analysis/commentary-generator with a new notes file
notes_r3.py (loaded last; its TEXT_RENAME runs after notes_r2's, and a "~" inside a word protects
an old name quoted in prose).  The new before/game.asm differs from round 2 only in region
headers/provenance (7 code regions and DmcSampleA now Observed) and mapping evidence, so every
round-2 name/comment carried over; observed/static markers follow pass-003 automatically.
gen.py gained one change: map data labels listed in notes_r3.DROP_LABEL are dropped (the
FixedTextA-D labels, superseded by the LadderColumn equates).

L009 corrections:
- 17:$B462 PromotionPaletteStep -> FadePaletteStep_B510: palettes are in bank 25 (read by
  LoadBgPaletteFrom25 / ScreenState 7), backdrop ramp $0F,$02,$03,$13,$22,$31, no caller,
  probably a leftover; bank-25 note describes the fade palettes $B3C0-$B56F.
- Debrief_ShowNumber and SndCmd_Unlisted_CB25: vestigial (not in step table $A104 / sound
  table; DebriefNumber unwritten; sole reference to orphan stream $D335-$D33E).
- Take-off ladder: FixedTextA-D -> LadderColumn5/4/3/2, ScreenState_Text8..C ->
  ScreenState_Ladder5/4/3/2/LadderGone, DrawFixedTextNtA/NtB -> DrawTileColumnNtA/NtB;
  TakeoffScreen header/substeps say a held A/B/Select/Start skips the animation; canopy at $15.
- Score display = stored value x 10000 (Score RAM note, cockpit $E746, ScoreRankScreen,
  Debrief_EventLine zero suffix).
- HorizonArtBank4: records 9, 10, 14-16, 20-22; bank-4 reads traced (r2-a).
- DmcSampleA / StartDmcSound runtime-confirmed (721 DMC reads $C000-$C2D0); sample B computed.
- Bank-1 PanelEvent_WeaponR/DecoyA/DecoyB/None2 headers name their PanelEventHandlers bits.

Concrete defects fixed in previously reviewed material:
- GroundKills -> PlanesDowned and DamageGroundTarget -> ShootDownObject: its callers are gun
  kills of the enemy aircraft (slots 1-2) and player-missile hits on any non-map-target
  object, and the debriefing caption at 17:$BC9D reads " PLANES  DOWNED ".
- Debrief_ShowScore/ShowBonus (text "not identified") -> Debrief_PlanesDownedPic/
  Debrief_PlanesDownedLine; captions named: TargetValueText ($A070, was called an "icon
  table"), PlanesDownedText, LandingScoreText, SortieScoreText, SkillValueTable.
- Debrief_LandingScore only displays LandingScore (old header said it adds it); abandoned
  sortie restores Score.  Debrief_SortieScore/Debrief_SkillBonus/DebriefScreen headers rewritten.
- MissileSpriteFrames -> GunTracerFrames (only reader FireGun; GunAnimTimer frames).
- FlightNmi_EndFade header: stale "$013F"/"$D4BC/$D4CC" replaced by NavDestination/FadePaletteA/B.
- CutsceneLoadObject header: documents the (mode, count) skip/copy/end format.

Optional polish from round 2 done: block comments for the 35 header-only routines of 30-39
instructions (all except FadePaletteStep_B510, DrawGameModeText, CycleWarningPalette and
InitSortieState, whose headers cover the whole body).

Verification: `commentary.py verify` byte_identical = true (verification.json); reading copy
refreshed; review.py rerun.  editorial_audit pending (final acceptance only).


## Round 4 commentary (2026-12-09, baseline pass-004)

Map changed (pass-004, 23fd78f6...e5): the whole round-3 commentary was preserved under
analysis/round-3/commentary/ (plus generator snapshot analysis/round-3/commentary-generator/),
then `commentary.py prepare` made a fresh byte-identical baseline (983 regions).  The new
before/game.asm differs from round 3 only in 40 region provenance headers (Static -> Observed);
no boundary, instruction or label change, so every round-3 name/comment carried over by
regenerating, and the regenerated source differed from round 3 only in those 40 markers
(verified byte-identical before any edit).  New notes file analysis/commentary-generator/notes_r4.py
(loaded last; TEXT_RENAME Debrief_SkillBonus -> Debrief_TargetValue).

L010 (redirect r3-a) applied:
- LaunchPlayerMissile: header rewritten (guided missile confirmed by a natural kill; caller spends
  the missile and plays launch sound $0A; below altitude 4 the launch is a crash: sound $18,
  SortieEnd $81, "CRASHED" debriefing with TARGET VALUE 0; natural crash uses SortieEnd 1).
- FlightControls: B needs a lock; once-per-main-loop polling on debounced Joy1Held drops short
  presses; B = missile confirmed (MissileStockC 30 -> 29).
- PauseScreen = the WSO screen $2F: opens on a released Select-alone press (20-frame hold worked),
  rows DEFENSES (e.g. FLARES) / navigation (BAIL OUT = NavDestination $FF) / MISSILES (e.g.
  MAVERICK).  "Abandon" wording replaced by bail-out everywhere (NavDestination, SelectState,
  PlayerStatusScreen mode 9 with the search-and-rescue / NO POINTS AWARDED text,
  Debrief_LandingScore, FlightNmi_EndFade, PauseScreen substeps).
- Debrief_PlanesDownedPic: block $A7D9 is the aircraft-with-missile-trail picture (seen).
- Debrief_SkillBonus -> Debrief_TargetValue (TARGET VALUE panel, 20000 at skill 0 = kill value).
- DropDecoy: DEFENSES FLARES supports the chaff/flares reading; branch comments added.
- Observed/static markers follow pass-004 automatically.

Concrete defects fixed:
- ShootDownObject header said "the old name ShootDownObject was wrong" (a TEXT_RENAME artifact);
  now quotes DamageGroundTarget.
- AggressionCheck header ("compares against the aggression level") -> returns the decoy timer
  length X = (8 - Aggression) x 16.
- Divide16, RotateVector, LoadPalette16, DrawTileBlock headers used raw zero-page addresses
  ($A2-$A9, $AC-$AF, $35, $B2) instead of the symbols in the operands; rewritten.
- CyclePaletteRamp: palette addresses corrected ($3F18 backdrop then $3F19-$3F1B).

Optional polish (round-3 list of 18 header-only routines of 25-29 instructions): headers revised or
block comments added for TileBufCellAddr (kept), DrawMissileVariantA (+ table MissileImageASprites
3:$BBE3), PasswordToText (+ HexDigitChars 17:$B4DC), NumberToDigits (digit loop; leading-zero loop
compares A instead of X - original quirk), EngineSoundNoise, Divide16, DestroyEnemy, CopyBlockToPpu,
CyclePaletteRamp, RotateVector, LoadPalette16, FlightNmi_LoadCockpit (#<CockpitImage operands),
DrawTileBlockAt, DrawTileBlock, DrawTileBlockRows, DropDecoy.  Also InitSortieState (+ table
EngageRangeBySkill 31:$E9D3), CycleWarningPalette and DrawGameModeText gained block comments.

Verification: `commentary.py verify` byte_identical = true, game.asm sha256
18d186d6c7ec3041dd1e64493592c2efdf35f7a3b2e50503cadcd9d1fd4331c5; reading copy refreshed
(`commentary.py read`); review.py rerun: 983/983 entries reviewed with source, 406 routine units +
39 named-table units.  editorial_audit pending (final acceptance only; audit not run).

## Final acceptance (editorial audit, map pass-004 unchanged)

Scope: L011 editorial items plus concrete naming inconsistencies; valid round-1..4 review credit reused (no whole-source
reread).  Generator: analysis/commentary-generator/notes_final.py (loaded last; FIX_TEXT regex prose fixes in notes.py);
review.py now splits spanning routine units across scaffold entries (514 continuation entries).
- L011: crash-debrief TARGET VALUE 0 explained (Debrief_PlanesDownedPic/TargetValue/EventLine); tables EventValueBase
  17:$A090, EventValueTable 17:$BF16, EventIconPtrs 17:$A0A0, WsoPanelEventBits 18:$8263; PauseScreen logged mapping;
  MissileStockL/C/R = Sidewinder/AMRAAM/Maverick, DecoyStockA/B = chaff/flares.
- Fixes: 17 raw RAM addresses in prose -> symbols; SetVisitedTargetBit "HUD refresh" -> radar-map redraw
  (MapRedrawRequest); pause/options -> WSO wording; preamble statement on address-based labels.
- uncertainties.md: decoy captions, WSO mapping and crash-debrief panel marked RESOLVED.
Verification: verify byte_identical (game.asm c9ac1efabd88200ed818829d08f8bf716a8e7b1acec105fd7eb55769dbec2de8); read ok;
audit ok (983 regions, 963 units, editorial_audit true; commentary/audit.json).  Details: commentary/editorial-audit.md.
