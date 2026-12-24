# Commentary uncertainties

State after round 2. Leads are in `analysis/leads.json`; none of the open points changes a code/data classification.

## Closed in round 2
- `EX_DUEL_SCENE`: no code ever sets it (RD-006).
- `DelayedFaller` (object $35): made by `SpawnerFallers`, last stage only (RD-007).
- `ShotLauncher` (object $38), `OBJ_SAUCER_SHOT` and `OBJ_BURST_UNUSED`: nothing creates them (RD-008).
- Secret route of stage $16: next stages and what is skipped are known (RD-009). The redirect round observed the start of it from an artificial entry; the whole route was not played.
- `StoneColossus` and `FloatingBeast`: both pictures were assembled and seen (RD-012).
- Loop remnant and terrain-lookup remnant in banks 28 and 30: leftovers of another build (RD-001, RD-003).

## Data without a known reader
- Banks 11 and 12 and the tails of banks 5, 8, 10, 13, 14 and 15 behave like random bits (RD-005). "Memory that was never written" is an inference; the origin is not known.
- Animation, offset and frame records whose names contain `Unread`; `Data_AfterPlayerFrames` (29:$B9E0); `UnusedBombBytes` (23:$B143); two bytes inside `GiantSkullPlaces` (23:$A8D6); `Data_SoundGap` (10:$B419); the eight bytes in bank 30 that look like (x, y) pairs.

## Variables without a known reader
- `PlayerSpare`, `PlayerDebugState`, `StatSpare`, `AttackRepeat`, `UnusedSceneFlag`, `UnusedNmiFlag`. They are written, but what they were meant for is not known.
- `StageHeaderSpare` ($0101) lies between the header index and the copied header. No code names it; only the clearing of RAM reaches it.

## Objects
- Type $1B (`LedgeUnroller`): the movement is clear, what the picture shows is not.
- Type $74 (`CreepingWall`): spiked blocks by its picture; its role in the last stage was not checked in play.
- All enemy, boss, stage and sound names are descriptive, taken from rendered sprites and behaviour. They are not official names; `game.asm` says so at the top.

## Code that looks like an oversight in the game
These are readings of the code, not observed in play.
- `DrainOrbHeal` (23:$B7D1): when the healing would reach the maximum, $20 is stored instead of the maximum.
- `ReaperCircle` and `ReaperSecondGhost` (23): the change of y for the ghost can never run.
- `DuelDragonChoose` (19:$A139): a comparison whose result is not used.
- `PullToCarrier` of every character: one store goes to the vertical speed although the sum is horizontal.

## Limits of the descriptions
- Behaviour was read from code and rendered pictures. Few descriptions were checked in the running game.
- Many animation numbers, timers and sprite positions remain plain numbers.
- Single metasprites, animations, placements and level blocks are described by family, not one by one.
- Routines marked "No caller found" were searched for in the static trace and the source, not proven dead.
