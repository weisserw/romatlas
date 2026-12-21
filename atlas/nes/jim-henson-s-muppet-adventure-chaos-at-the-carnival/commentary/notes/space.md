# Space (banks 8/9) commentary notes, round 2

Resolved by pass-002: all formerly unclassified bank 8/9 ranges (handler lists, the
~1,170 bytes of list-reached handler code, frame tables, templates, placement/spawn data).
$956B is Space_LocalStreamTable (one-word stream table plus an empty $FF stream).
Space_ScreenSpawnPtrs has 34 entries; the carry label at $ADD5 was removed (it is entry
24 of the 33-word Space_ScreenPlacementPtrs).

## Tentative meanings (static reading only)
- Type roles in the list labels (homer, seeker, charger, shooter, weaver, barrier,
  container, switch, goal) are mechanical names from the handlers, not seen on screen.
  Check: bounded run to the late screens, log objType of slots 1-9 against the sprites.
- Type 16 goal: 20 explosion bursts, then layout $9A94 (assumed to be the key), touched
  -> keysCollected bit 2 and modeStep 5. Unlock = spaceChargerKills ($02E0) >= 10, counted
  only for chargers (type 9) destroyed while hovering (state 2).
- Camera state 4 cycles paletteBuffer+10 through $06/$16/$26/$36 until goal state 7;
  read as a warning flash (tentative).
- $8606-$8615 (16 bytes after Space_TypeHandlerLists), $94A4-$94A7 (14 1E 28 3C) and
  $B972-$B9A1 (spawn-record-shaped) have no reader; left as generic data.

## Mechanics checked or worth a runtime check
- Space_ChargerStateInit / Space_GoalStateInit store their timer through the X returned
  by Space_InitObjectFromType (palette*4+3 = 23), i.e. into objWorkA+7 ($0258), so a
  charger hovers 256 frames, not 120. Confirmed at runtime for chargers (r2-a, edited
  snapshot with $02E0=0: $0258=$78, slots 5/6 each in state 2 for exactly 256 frames).
  The goal init has the same pattern (type 16 also uses palette 5); static only.
- Space_GoalJitterPosition ($903F) runs with X = objType*2 = 32, so its first "-7"
  writes $0410 (objYPos+32). Check what $0410 holds in this stage.
- Slot 15 (control slot): no writer of objType+15 found; it should idle in type 0.
  Space_PlayThrustNoise tests its state (0 or 3). Confirm objType+15/objState+15 stay 0.

## Unreferenced code (no JSR/JMP, list word or pointer in banks 8/9/14/15)
$8122, $8CF5, $936F, $941D, $94A8, $95F2, $9606, $9617, $96E3, $970D, plus the RTS-only
targets $9383-$9387 and $940A-$940B named by the unreferenced lists $9373 and $9388.
