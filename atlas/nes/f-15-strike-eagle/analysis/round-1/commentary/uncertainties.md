# Commentary uncertainties

Carried from phase 1 and found during the round-1 commentary pass.

## Banking
- Bank-18 calls into $A000-$BFFF are bound to bank 17 (the screen-system bank the
  front end keeps mapped; code exists there at every such target), except calls
  preceded by `SelectBankA000 #7` (bank 7).  Several targets also decode as code in
  banks 1/3, so this binding is an inference from the front-end banking convention,
  not from a traced bank context for every site.
- RunCutsceneScript ($E203) maps bank 24 at $8000 when $89 bit 4 is set and later may
  `jsr $800F`, which is code only in bank 18.  Whether that path can execute with bank
  24 mapped is unresolved.
- NMI pointer targets $800C (bank 18, resolved by the bank-18 vector table).  $A27E and
  $A396 are now bound to bank 5 (CutsceneNmi_Upload1, EndScene_Setup): both are complete
  NMI handlers there, and bank 5 is mapped at $A000 by RunCutsceneScript.  Not proven by
  a trace.
- RunCutsceneScript reaches `jsr $800F` only when the mission is over (map tile type is
  not $0F and the primary TargetCoords entry is zero); with MapTileInfo bit 4 set bank 24
  is then still mapped at $8000 unless something in between remaps it.

## Meanings not established
- Part 2 readings (tentative, from code only): $16 DecoySelect with decoy stocks
  $47-$49 and timers $77/$78 (two countermeasure kinds, probably chaff and flares);
  $19 GunAmmo (A button = gun, B = guided missile); $0500 is the 14 x 32 cockpit-window
  tile buffer.  Opt013F ($013F) also selects the direction-arrow destination
  (target or home base); MenuToggle ($0112) remains unknown.
- Object slots ($0421-$0480) and actor records ($04A2-$04F1) now have field symbols;
  ActorSpare (+$0F) has no access, OBJ_FLAGS bit 7 has two class-dependent meanings,
  and why DrawMissileActor picks its image by the sign of ObjSlotFlags is not
  understood.  $79, $90, $94, $8C/$8D, $04A1 stay numeric.
- `Throttle`-like naming: $2B was identified as Airspeed and $2D as ThrottleSetting
  from FlightModel; $25 Thrust.  $6F is probably damage taken (ends the sortie at $C8).
- Bank 3 renderer and bank 5 handlers were read in part 2 and renamed; remaining
  tentative points: air scenery as clouds/flak, the landing-score terms, and what the
  post-landing script shows.
- The DMC sample block in bank 30 $C000-$C34F: StartDmcSound points $4012 at it, but
  individual sample boundaries are not established.
- Unreferenced data in bank 31: $FADB-$FAFF and $FF5B-$FFF0 (no reader found).
- Data banks 0, 2, 4: no immediate bank selection found; they may be selected through
  a table that was not traced.

## Part 3 additions (round 1)
- AltPalettes ($35): alternate palette table chosen at random per mission; night/dusk lighting is a guess.
- AfterburnerDelay ($71): five-frame hold before throttle step 10 -> 11 with sound $1A; "afterburner" is an interpretation.
- PasswordFlag ($0113): one bit saved in password byte 7 bit 7; no reader besides BuildPassword found.
- TargetArrowOff ($04A1): hides the target arrow on missions 9 and up (rules in FlightNmi_StartSortie / FlightNmi_Restart / TargetDestroyed); the game reason is unknown.
- TargetDestroyed: map objects of type $0B and above raise or refill Fuel when destroyed; reading as a fuel supply is tentative.
- ComputeHeightOffset: the "+$0C" step keeps only the carry into the high byte (low-byte sum discarded); documented as original behaviour, effect not measured.
- RunBriefingScript: by its call site (MissionLoop_InitSortie) and Cutscene_Takeoff/Landing helpers it is the sortie-start scene; the historical name is kept.
- EventCellX/EventCellZ ($0640/$0620): the -3 bias of the X cell is unexplained (probably a screen offset in the debriefing map).
