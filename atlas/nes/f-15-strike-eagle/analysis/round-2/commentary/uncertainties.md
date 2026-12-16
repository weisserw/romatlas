# Commentary uncertainties

Carried from phase 1 and the round-1 commentary (full round-1 copy:
analysis/round-1/commentary/uncertainties.md), updated in round 2 (map pass-002)
with the redirect r1-a / L007 / L008 findings.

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
  (GunAmmo 235 -> 233; DecoyStock 24 -> 23, both timers 112).  Which countermeasure kind
  (chaff/flares) each timer models remains an interpretation.
- RESOLVED (round 2): $013F is NavDestination (pause row 1): nonzero = arrow/map marker to
  the first remaining target, 0 = home base, negative = abandon the sortie.  The round-1
  note on UpdateTargetArrow had the zero/nonzero cases reversed; corrected from the code.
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
- FixedTextA-D (17:$B86A..): map labels say "text" but the records are tile columns drawn
  by screen states 8-$0C during the take-off animation; what the column depicts on screen
  was not checked.
- Score digits: ScoreRankScreen and Debrief_EventLine append "0000"/zeros after the four
  digits; the displayed unit is not confirmed.
- Debrief_ShowScore/Debrief_ShowBonus: exact text not identified.

## Data blocks
- RESOLVED (round 2, L007): banks 0/2/4 are HorizonArtBank0/2/4, selected through byte 3 of
  HorizonViewTable (31:$EEE6, 24 x 8 bytes).  Bank 4 reads were not traced; the art-block
  layout inside the banks is not mapped.  HorizonViewTable byte 5 has no reader found.
- RESOLVED (round 2): the operands $EF57/$EF6F/$EF8B/$EF9F/$EFAB are bases indexed with
  X = $FD-$FF; the palette ramps really live in PaletteData ($F054, $F06C, $F088, $F09C,
  $F0A8).  The round-1 note placing ramps at $EF57-$EFAB was wrong.
- DMC samples (L007): DmcSampleA $C000+721 and DmcSampleB $C140+513 (overlapping) are
  computed from StartDmcSound, not runtime-verified.  Check: trace $4012/$4013 writes after
  sound commands $1A and $0C.
- Unreferenced fill: 31:$FADB-$FAFF ($41/$0F pattern), 31:$FF5B-$FFF0, 17:$BF87-$BFFF and
  18:$9F75-$9FFF ($BE/$F0 pattern), 18:$9F71-$9F74 ("AL" residue), 30:$C341-$C34F (zero),
  1:$BFDC-$BFFF.  Re-checked in redirect r1-a; generic data.
- Bank 5 $AAE4-$BFFF (cut-scene script data), bank 7 $8000-$ACBF and $AD17-$BFFF
  (screen/award data), bank 16 $833C-$9FFF (mission maps): consumers are named in the
  source notes; record formats are only partly decoded.
- Callerless code kept from phase 1: 17:$B462 PromotionPaletteStep, 17:$BE6B
  Debrief_ShowNumber, 30:$CB25 SndCmd_Unlisted_CB25 (no caller found in a whole-PRG search).
