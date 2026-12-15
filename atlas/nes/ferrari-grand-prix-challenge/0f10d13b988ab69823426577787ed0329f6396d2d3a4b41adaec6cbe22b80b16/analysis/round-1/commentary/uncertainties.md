# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Pit lane: PitState ($0635) and the trackside sequence ($0632) are read as pit-lane entry,
  stop (state 7 pit stop screen after PitStopTimer reaches $40) and exit. The state-7 link is
  exact; that the BgPatch animations draw a pit-lane entrance is a hypothesis.
- RaceEndReason 2/3/4 meanings (falling behind EliminationPos, an opponent-contact rule, the
  crash timer) are read from the setting code only; only reason 1 (finished) is clear.
- EliminationPos ($06CD) being a "must beat" position is tentative.
- State 24 = "not qualified" is inferred from the comparison direction in UpdateDriving
  ($F33A-$F361); not observed.
- State 11 as the attract demo and state 15 as a second attract screen are tentative; states
  5, 9, 17-20 unknown.
- Sound driver: command ranges are read from the decoder; envelope/vibrato details and the
  effect-engine variables ($07A2-$07DF) are not established.
- RoadObj*/LaneObj*/EventObj* roles (roadside scenery sprites, a lane object, an event object)
  are mechanical; what the objects depict is not established.
- Region contexts for fixed-bank code that reads $8000-$BFFF tables are the phase-1 tracer's;
  the unclassified-range notes list only consumers inside switchable banks to avoid
  misattributing those reads.
