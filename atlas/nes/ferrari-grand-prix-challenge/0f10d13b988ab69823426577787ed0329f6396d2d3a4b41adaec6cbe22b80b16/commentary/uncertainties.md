# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Pit lane: PitState ($0635) and the trackside sequence ($0632) are read as pit-lane entry,
  stop (state 7 pit stop screen after PitStopTimer reaches $40) and exit. The state-7 link is
  exact; that the BgPatch animations draw a pit-lane entrance is a hypothesis.
- (Resolved in round 2) RaceEndReason 2/3/4 and EliminationPos: see Round 2 below.
- (Resolved in round 2) State 24 = "YOU FAILED TO QUALIFY"; states 5, 9, 11, 17-20 identified.
- State 15 as a second attract/licence screen remains tentative.
- Sound driver: command ranges are read from the decoder; envelope/vibrato details and the
  effect-engine variables ($07A2-$07DF) are not established.
- RoadObj*/LaneObj*/EventObj* roles (roadside scenery sprites, a lane object, an event object)
  are mechanical; what the objects depict is not established.
- Region contexts for fixed-bank code that reads $8000-$BFFF tables are the phase-1 tracer's;
  the unclassified-range notes list only consumers inside switchable banks to avoid
  misattributing those reads.

## Round 2 (pass-002)
- Resolved from the screen texts read by the newly classified handlers: RaceEndReason 2 =
  OVER POSITION LIMIT (EliminationPos is a position limit), 3 = YOU WERE LAPPED (set by the
  leader-overtakes rule in UpdatePlayerEvents and by the pit stop screen), 4 = YOU CRASHED.
  State 5 = Grand Prix result, 9 = drivers' table, 11 = demo intro, 17 = constructors'
  table, 18 = champion screen, 19 = continue/save choice, 20 = restart code shown,
  24 = failed to qualify.  The reading rests on texts and control flow.  (Round 3: states 5,
  9, 17 and 19 were later reached in the r2-a restart-code session, 21 -> 5 -> 9 -> 17 -> 19
  -> 2; the others were not checked in a trace.)
- Pit stop (state 7): the A/B alternation, the clock and the position penalty are exact
  mechanics; that steps $1F/$23 draw and remove tyres and that the sprites are crew members
  and the car is an interpretation of the sprite/tile writes.
- ChampData384/3C0 record layout: driver ids ($15 = player) followed by digit fields that are
  probably points; not decoded.
- State 14 result animation (State14_AnimateResult): what the cycling tiles and sprite frames
  depict is not established.
- L-017 fragments (C3E4 debug cursor, F243 scenery row copy, SoundFx* writers, FDBD, trampoline
  copies, PrintHexByte, AB56, 9147, 9FB4, F4F6, F9BB): no caller; described as unreachable or
  unused in this build, which is a static statement (no runtime proof of absence).
- SoundBank6Trampoline calls $81CB, which is only an RTS, so the sound calls of the pit stop
  ($0C) do nothing in this build.  Whether this is a deliberate stub is not known.
- DrawSceneryRows returns before its copy loop; the scenery rows of the race screen are
  therefore not drawn by it.  Round-1 traces did not flag missing scenery, so the rows are
  probably drawn elsewhere (e.g. the bank-1 scenery column writer); not verified.
- Data tables inside generic L-014 blocks were labelled only where a reader defines the start
  (RoundRecordTimes, TrackLength_*, DriverNames, ...); extents are from strides and region
  bounds, and some tables run past their region end (PitCrewStepY/Attrs, DriverCountryCodes).
- 3 unknown bytes (L-016) remain unclassified with notes.  (Round 3: two were classified;
  see below.  Round 4: the third is a Manual fallback; none remain unknown.)

## Round 3 (pass-003)
- ResetStubCopy16k_6_OldRts (bank 12, $60 after the stub) and ColdStartNop (fixed bank $C095)
  are read as leftovers of an older stub/body layout, from the comparison with the stale
  bank-8 image.  Both are unreferenced and unfetched; "unreachable" is a static statement.
- Bank 12 $86DC (L-019) stays unknown: a $60 after `JMP EffectsTick` and before the next
  subroutine.  Orphan RTS and padding are equally supported; no reference, fetch or second
  build of the sound driver is known.  (Superseded in round 4 for classification only: see
  the Round 4 section.  The ambiguity itself is unchanged.)
- L-018 provenance upgrades (7 regions now Observed) change no names or interpretations.
  Nine regions are only partly fetched and stay Static; their comments make no
  execution claims either way.

## Round 3 final acceptance
- 129 indexed tables got data labels (notes/08-final-labels.txt).  Where the purpose is not
  established the names are mechanical (RoadObjFrameTiles_AE4B, OpponentTable_DDAA,
  AttractText_90A9, ...) and the extents are the read range or the gap to the next label;
  table boundaries inside large generic regions (0:82B0, 12:88D0, 14:D454...) remain inferred.
- Fixed-bank reads of $8000-$BFFF stay raw (ResetRaceState $8125/$8145 in 16K bank 1,
  UpdateOpponents $8142/$8143, DrawRaceNametables/DrawHorizonStrip $A5B0-$A9B0): the mapped
  bank is a run-time choice and the phase-1 region context for these reads is not reliable.
- PRG_BANK1_SPRITES was renamed PRG_BANK1_SCENERY: roadside sprites are drawn from 16K
  bank 0 (PRG_BANK0_ROAD); 16K bank 1 holds scenery, trackside animation and race records.

## Round 4 (pass-004)
- Bank 12 $86DC (physical 100076, L-019) is now the Data region UserFallbackData_b12_86DC with
  Manual provenance, applied only because the user explicitly directed a generic-data
  fallback for the residual byte.  No new evidence was found: its meaning is unknown, nothing
  reads or reaches it, and the orphan-RTS and padding readings stay equally supported.  The
  name is mechanical on purpose; the source note says it may be a vestigial RTS and invents
  no role.  Evidence-backed (Observed/Static) classification is 262159/262160 bytes.
