# Commentary uncertainties

Carried from phase 1 and the round-1/2/3 commentary (full copies:
analysis/round-N/commentary/uncertainties.md, N = 1-3), updated in round 2 (map pass-002,
redirect r1-a / L007 / L008), round 3 (map pass-003, redirect r2-a / L009), round 4
(map pass-004, redirect r3-a / L010) and at final acceptance (map pass-004 unchanged,
redirect r4-a / L011).

## Banking
- Bank-18 calls into $A000-$BFFF are bound to bank 17 (the screen-system bank the
  front end keeps mapped; code exists there at every such target), except calls
  preceded by `SelectBankA000 #7` (bank 7).  Several targets also decode as code in
  banks 1/3, so this binding is an inference from the front-end banking convention,
  not from a traced bank context for every site.
- RESOLVED (round 2, L008): RunCutsceneScript's final `jsr $800F` (Front_RunPostSortie)
  does not run with bank 24 mapped.  While the foreground waits on FrameSyncFlag, the
  sortie-over branch of FlightNmi_Frame maps bank 18 at $8000; $E2C5 and $800F were
  observed with banks [18,5,30,31] (artificial landing scenario, redirect r1-a).
- RESOLVED (round 2, L008): $A27E (CutsceneNmi_Upload1) and $A396 (EndScene_Setup) run
  with bank 5 at $A000 (observed with [22|24,5,30,31] and [16,5,30,31]).  Their install
  immediates are now written with the bank-5 symbols.
- Bank-17 code reads RankNamePtrs from bank 18 at $8000 (screen-system convention; the
  read was observed producing "YOU ARE PROMOTED TO MAJOR").

## Meanings
- RESOLVED (round 2): A = gun, B = guided missile, Start (held about 8 frames, acts on
  release) = decoy.  DecoySelect/DecoyStock*/DecoyTimer* readings confirmed at run time
  (GunAmmo 235 -> 233; DecoyStock 24 -> 23, both timers 112).  Round 4: the WSO screen's
  DEFENSES row reads FLARES (r3-a).  RESOLVED at final acceptance (L011, redirect r4-a log):
  DecoySelect $FF = FLARES (DecoyStockB, DecoyTimerB), +1 = CHAFF (DecoyStockA,
  DecoyTimerA); value 0 (the standard single DecoyStock) was not offered at skill 3 and
  its caption was not seen.  That the chaff timer's bit-5 missile group is radar-guided
  is an inference only.  AggressionCheck returns the decoy timer length
  (8 - Aggression) x 16 (112 = Aggression 1).
- Round 4: FlightControls runs once per main-loop iteration on debounced Joy1Held, so short
  presses can be missed (r3-a: short B presses and 4-frame Select presses ignored; 20-frame
  Select opened the WSO screen).
- RESOLVED (round 2): $013F is NavDestination (pause row 1): nonzero = arrow/map marker to
  the first remaining target, 0 = home base, negative = abandon the sortie.  The round-1
  note on UpdateTargetArrow had the zero/nonzero cases reversed; corrected from the code.
- RESOLVED (round 4, L010): NavDestination $FF is "BAIL OUT" on the WSO screen ($2F,
  PauseScreen; rows MISSILES e.g. MAVERICK, DEFENSES e.g. FLARES, navigation/BAIL OUT).
  Bailing out leads to PlayerStatusScreen mode 9: "... BAILS OUT AND IS PICKED UP BY AIR
  FORCE SEARCH AND RESCUE / NO POINTS AWARDED"; Debrief_LandingScore's restore of Score is
  the no-points rule.  RESOLVED at final acceptance (L011, redirect r4-a
  wso_rows_log.json): PauseCursor 0/1/2 = DEFENSES (right) / NAVIGATION (centre, initial)
  / MISSILES (left), Right decrements and Left increments with wrap; WeaponSelect
  $FF/0/+1 = SIDEWINDER/AMRAAM/MAVERICK (so MissileStockL/C/R in the alternate layout);
  NavDestination 1/0/$FF = TARGET/BASE/BAIL OUT.  Logged from an artificial-ancestry
  snapshot at skill 3 without resuming the flight.  Still open: sound $2C on the bail-out
  fade (probably an ejection sound) and the missile type caption of the standard layout's
  single stock (MissileStockC, skills 0-1).
- RESOLVED (round 2): $0112 (was MenuToggle) is MusicOn: the options row reads
  "MUSIC ON"/"MUSIC OFF" (bank-15 $A2D1/$A2DD) and it gates the in-flight combat music.
- RESOLVED (round 2, L008): 18:$89C1 is PilotCodeScreen (pilot-code display), not a
  promotion screen; promotion text is drawn by Debrief_Promotion.
- RESOLVED (round 2, L008): 18:$93B2/$93B7/$93BC/$93C1 (were InfoScreen_*) are the
  options-screen redraws OptionsRedraw_Mode1/_Mode2/_Mode3/_Saved, installed by
  DrawGameModeText per GameMode and observed naturally.
- RESOLVED (round 2): EndScene_* (bank 5) is the end-of-sortie scene, run after every
  sortie end; the game has no separate ending (after mission 11 play returns to mission
  selection).
- The screen layouts $0C/$0F/$04/$10 used by the OptionsRedraw_* entries differ per mode;
  their visual differences were not compared.
- Object slots ($0421-$0480) and actor records ($04A2-$04F1): ActorSpare (+$0F) has no
  access, OBJ_FLAGS bit 7 has two class-dependent meanings, and why DrawMissileActor picks
  its image by the sign of ObjSlotFlags is not understood.
- Bank 3 renderer / bank 5 handlers: air scenery as clouds/flak, the landing-score terms
  (DrawLandingGuide), and what the post-landing script shows remain tentative.
- AltPalettes ($35): alternate palette table chosen at random per mission; night/dusk
  lighting is a guess.
- AfterburnerDelay ($71): "afterburner" is an interpretation.
- PasswordFlag ($0113): one bit saved in password byte 7 bit 7; no reader besides
  BuildPassword/PasswordScreen found.
- TargetArrowOff ($04A1): the game reason for hiding the arrow on missions 9 and up is
  unknown.
- TargetDestroyed: types $0B and above refuel; reading as a fuel supply is tentative.
- ComputeHeightOffset: the "+$0C" step keeps only the carry (original behaviour).
- RunBriefingScript is the sortie-start scene; the historical name is kept.
- EventCellX/EventCellZ: the -3 bias of the X cell is unexplained.
- RESOLVED (round 3, L009): FixedTextA-D (17:$B86A..) are the boarding-ladder frames of the
  take-off animation (now LadderColumn5..2; map labels unchanged).  Seen in a natural run;
  a held A/B/Select/Start skips the animation.
- RESOLVED (round 3, L009): displayed scores are the stored value x 10000 ("0000" suffix;
  on-screen "LANDING SCORE 180000" and cockpit "180000").  The PLANES DOWNED count is shown
  without the suffix.
- RESOLVED (round 3): Debrief_ShowScore/ShowBonus are the planes-downed section
  (Debrief_PlanesDownedPic/Line; caption " PLANES  DOWNED " at 17:$BC9D).  $017F is
  PlanesDowned and DamageGroundTarget is ShootDownObject (callers: gun kills of enemy
  aircraft, missile hits on non-target objects).  Round 4 (L010): the 6x6 block $A7D9 is the
  aircraft-with-missile-trail picture, seen with PLANES DOWNED 1 after a natural missile kill.
  Whether a missile can hit objects other than aircraft (which would also count) was not
  checked.
- Round 4 (L010): Debrief_SkillBonus renamed Debrief_TargetValue.  It is the "TARGET VALUE"
  panel of the planes-downed section: SkillValueTable[SkillLevel] x 10000, 20000 at skill 0,
  equal to the in-flight award for an aircraft kill, so probably the value of one plane at the
  current skill.  Skills 1-3 were not checked on screen.  RESOLVED at final acceptance
  (L011, redirect r4-a from saved r3-a coverage): the crash debriefing's "TARGET VALUE 0" is
  drawn by Debrief_EventLine (step 17) through the event-code $0F path, value
  EventValueTable[$10] = 0, into the same $01D7 panel; the caption rows are the
  TargetValueText left in DebriefLineBuf.  EventValueBase ($A090) and EventValueTable
  ($BF16) are now named.  Which in-game event logs code $0F is not confirmed (one
  artificial sample); no claim that $0F means "crash".
- RESOLVED (round 4, L010): LaunchPlayerMissile is the player's guided missile (a natural
  launch downed an aircraft, MissileStockC 30 -> 29, PlanesDowned 0 -> 1).  Below altitude 4
  the launch is treated as flying into the ground: crash sound $18, SortieEnd = $81, debrief
  "CRASHED"; the missile is still spent.  A flight-model crash uses SortieEnd = 1; what the
  $81 vs 1 distinction changes later was not traced.
- NumberToDigits: the leading-zero loop compares A, not X, with 4, so a value of 0 blanks all
  four digits and scans on into TextBuf+4 (original behaviour, not a disassembly error).

## Data blocks
- RESOLVED (round 2, L007; round 3, L009): banks 0/2/4 are HorizonArtBank0/2/4, selected
  through byte 3 of HorizonViewTable (31:$EEE6, 24 x 8 bytes); bank 4 by records 9, 10, 14-16
  and 20-22, reads traced in redirect r2-a.  The art-block layout inside the banks is not
  mapped.  HorizonViewTable byte 5 has no reader found.
- RESOLVED (round 2): the operands $EF57/$EF6F/$EF8B/$EF9F/$EFAB are bases indexed with
  X = $FD-$FF; the palette ramps really live in PaletteData ($F054, $F06C, $F088, $F09C,
  $F0A8).  The round-1 note placing ramps at $EF57-$EFAB was wrong.
- DMC samples: DmcSampleA $C000+721 is runtime-confirmed (721 DMC reads after sound $1A,
  redirect r2-a).  DmcSampleB $C140+513 (overlapping) is still computed from the immediates;
  command $0C has no known natural trigger.
- Unreferenced fill: 31:$FADB-$FAFF ($41/$0F pattern), 31:$FF5B-$FFF0, 17:$BF87-$BFFF and
  18:$9F75-$9FFF ($BE/$F0 pattern), 18:$9F71-$9F74 ("AL" residue), 30:$C341-$C34F (zero),
  1:$BFDC-$BFFF.  Re-checked in redirect r1-a; generic data.
- Bank 5 $AAE4-$BFFF (cut-scene script data), bank 7 $8000-$ACBF and $AD17-$BFFF
  (screen/award data), bank 16 $833C-$9FFF (mission maps): consumers are named in the
  source notes; record formats are only partly decoded.
- Callerless code kept from phase 1 (no caller in any static reference form; redirect r2-a):
  17:$B462 FadePaletteStep_B510 (was PromotionPaletteStep; fades with bank-25 palettes
  $B510-$B56F, the "promotion" role was unsupported), 17:$BE6B Debrief_ShowNumber (absent
  from step table $A104, DebriefNumber never written) and 30:$CB25 SndCmd_Unlisted_CB25 (sole
  reference to stream $D335).  All three read as vestigial; reachability stays unknown.
- Bank 25 fade palettes $B3C0-$B56F are described in the bank note but not split out.
