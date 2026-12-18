# Commentary uncertainties

Names of enemies and bosses describe behaviour read from the code or the look of
the object in pictures from bounded runs. They are not official names.

- Types pictured only by artificial spawning: $30-$33, $39, $5C, $60, $65, $6C,
  $75, $8B, $B1, $B2 and $B4 with the sprite banks of a place that creates them;
  $59 and $C8 with assumed banks, since no creator was found. The picture of $CC
  is unclear, and $CE and $CF were not reached. $2C-$2F are spawners and draw
  nothing. No creator was found for $24 either.
- Pictures that can be read in more than one way: `GroundHopper` (a white jointed
  figure, perhaps a glove), `VehicleBoss` (probably a fire engine) and
  `GiantRabbitBoss` (a rabbit head, apparently a machine).
- `NmiExit` adds a zero-page byte to the random seed, indexed by the stack
  pointer. Seen in runs, usually zero. Whether page one was meant is unknown.
- `UnusedStageKanjiTiles`, `UnusedTitlePlanetOf` and `UnusedTitleInterior`
  (bank 14) have no reader. With the tiles of character bank $1C they show a
  kanji for each stage and two Japanese title lines. That they are left over
  from the Japanese edition is a guess.
- Tables without readers: `UnusedFallerStrengths`
  and `UnusedDiverStrengths` in bank 5 have the form of strength tables.
- Routines without a known caller are marked as such in the source (in banks 0,
  2, 4, 11, 14 and 15). The two at 0:$869F and 4:$B6BC are single instructions.
- Sounds $0E, $2D, $3A and $41 are not requested by any code found.
  Their names say so, and their descriptions come from the stream contents.
- Stage 0 can be chosen in the CONFIG.SYS menu once sound test 5 has unlocked its
  AREA row, and it runs (one run, controller only). What it was made for is
  unknown; a test stage is a guess.
- Stage data: formats were read from the code that uses them. Map rows, overlay
  rows and timelines were not described one by one; their number is an ordinal.
- Overlay strand leftovers (`...UnusedStrand...`, `Stage2UnusedRows`) have no
  pointer; calling them leftovers is an inference.
- `SharedVar0` to `SharedVar3` have further names for single screens or fights;
  some stores clear them in passing and keep the neutral name.
- Banks $40-$47 and $50-$53 of the character data are all $FF. No selector found
  in code or stage data chooses them. Banks $63 and $64 are selected by bomb
  type, seen in one artificial run for each type.
- Some results are computed and not used: a height at 6:$B19B, two reads at
  5:$B165 and a subtraction at 5:$AC0F. They are kept and noted in the source.
- `ENC_A_UNUSED` is tested by the encounter code, but the test has no effect
  that was found.
- Flag bits have named constants where their use was established. Sprite palette
  numbers, star speeds, stage numbers and PPU addresses stay plain numbers, as
  does one upload flag value at 0:$889E.
- Remaining immediate pairs that happen to match a labelled address were reviewed
  and judged to be coordinates, speeds or tile numbers.
- Faults of the game described in comments (tests that never succeed, tables that
  are too short, a wrong register) follow from the instructions. Only those that
  say so were also seen in a run. What the authors meant is inferred.
- Statements about what protects the player, hides a fault or saves time are
  readings of the effect, not known intentions.
