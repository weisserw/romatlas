# Gameplay research

Game identified locally from title screens: Don Bluth's Dragon's Lair (NES, CSG Imagesoft /
Motivetime, (c)1990), 128 KiB UxROM, CHR-RAM. Region/revision not established (NTSC emulation only).

## External sources
No online research performed in round 1: the level/progression RAM contract was recovered
directly from code (below), which was sufficient for targeted warps. Treat everything here
as local findings from this ROM, not external guidance.

## Local findings (confirmed against this ROM unless marked)
- Controls: joypad read at $C18E into $032C (held), $032E (previous), $032D (new presses,
  latched). Start = bit $10, Select = bit $20 (Select checked at $D73E as pause).
- Boot: two credit screens (~600 frames) -> Start -> OPTIONS screen (PLAYERS / MUSIC,
  "PRESS START TO PLAY"); Start begins the game at $D579 (clears $0681/$0682). Options
  screen times out to the title/attract loop (~540 frames).
- Level variables: $0681 = starting level, $0682 = sublevel/checkpoint, $0683 = demo flag,
  $05F1 = current level (player-1 copy; $05E5..$05F6 per-player block swapped with
  $05F7.. by $D7C8 for 2-player alternation). Levels 0..7 (tables indexed by $05F1 have 8 entries).
  - 0: drawbridge/moat (start), 1: castle hallway (arched doors), 2: wooden-beam room,
    3: arched hall / blue rocks, 5: cave (green creature), 6: elevator shaft hub,
    7: throne room (Singe/witch figure), 4: black screen after warp (no event list,
    bank 5 code active; not in hub exit tables) - unresolved.
  - Flow (from code $F55E-$F642): level 0 complete -> level 1; levels other than 0/5 ->
    level 6 hub; hub exits chosen by tables at $F597/$F59F (lo/hi) -> $F5A7.. by $05F2
    and Dirk X ($0390); level 5 complete -> $05F1=$63 and EndingSequence $E19E.
- Lives: tile digits $05ED/$05EE ($F6 = '0'); game over when they reach $FF/$FF after
  a death at 00 -> TOP SCORES screen. Gold: tile digits $05EA-$05EC; nonzero gold at
  level completion shows the GOLD BONUS tally (bank 6 $808C).
- Attract demo ($DB88) picks a random (level, sublevel) from $DBC4/$DBCC.

## Practical warp recipe (artificial, used in round 1)
From the options-screen snapshot: step one operation, write $0681=L, $0682=sub, $0683=0,
then set PC=$D581 (StartGameAtLevel: resets stack and runs the ordinary level-start path).
See analysis/scenarios.json for exact budgets.
