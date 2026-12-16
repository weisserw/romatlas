# Gameplay research

## Identification (confirmed locally, round 1)
- Title screen (frame ~240 after reset): "Cybernoid: The Fighting Machine", (c)1989 Acclaim,
  "Nintendo program", "PRESS START TO PLAY". NTSC iNES mapper 3, 32 KiB PRG / 32 KiB CHR.
- After Start: "CHOOSE LEVEL OF DIFFICULTY USING THE SELECT BUTTON" (Easy/Hard/Lethal), today's
  high score, rotating ship/weapon info panels. Start again begins play (Easy by default).

## External sources (hypotheses, not ROM evidence)
- https://en.wikipedia.com/wiki/Cybernoid , https://www.mobygames.com/game/8147/ ,
  https://tasvideos.org/951S (NES TAS, 04:46), https://nesguide.com/games/cybernoid-the-fighting-machine/
- Sources disagree on structure (3 levels vs 4 areas); flick-screen rooms; collect cargo; one-hit
  deaths, 9 lives; NES has three skill levels and a music/SFX option.

## Local observations (round 1, debugger-confirmed)
- Controls (emulator.input uses `{"buttons":[...],"port":1}` held-set semantics): d-pad moves ship
  freely (8-way, walls block/slide), A = fire, Select = cycle special weapon (Bombs -> Genocide ...),
  B = special weapon. Joypad byte stored at $0734 / $FB (bit7 A ... bit0 Right).
- HUD: lives at $00BE? (shows 9; uncertain - value changed during play, do not rely on it),
  time digits likely $06D8-$06DA (counts down from 0791).
- Room 1 exit: fly left along the top then down off the bottom-left (x<=$20) -> room 2.
- Room number is $0016 (1-based, linear). Code $93 94: rooms $10 and $28 are special
  (end-of-level cargo/credit check); $82E3: room $4D (77) sets $07FF=3 and jumps to $802B (ending).
- Room transition: $00BD=1 makes the main loop ($83F8) flip nametable and `inc $16`; the next
  room is pre-drawn into the hidden nametable.

## Room warp recipe (artificial; RAM only, ROM unchanged)
From any in-room state (snapshot `room2`): write $0016 = N-2 and $00BD = 1, run 60 frames
(this shows a mis-drawn room N-1 while room N is predrawn), write $00BD = 1 again, run 60
frames -> room N with correct graphics. Verified for N = 10, 11, 16, 17, 40, 41, 77.
- N=16 and N=40: "SORRY YOU HAVE EARNED NO ADDITIONAL CREDITS" end-of-level screen.
- N=77: ending sequence (ship flying across starfield), $07FF=3.
See analysis/scenarios.json for the full sweep record.

## Round 2 redirect (r02-a01): level structure and level exits
- Rooms 1-15 = level 1, 17-39 = level 2, 41-74 = level 3. Rooms 16 and 40 are the level-end (bonus)
  rooms, 75 and 76 are the level-3 end rooms, and 77 is the ending. Room N uses RoomPtr, RoomObjPtr and
  RoomExitDir entry N-1, because each room is pre-drawn while the previous one is on screen.
- **Leaving a level.** The last room of each level (15, 39, 74) holds a teleporter (block 52). Its top row
  of tiles $D0-$D3 is the trigger. When the ship sits on the strip, a warp animation plays (ShipDeathTimer)
  and the ship lands on the pad in the level-end room. The remaining time is then added to the score.
  Once the time reaches 0, pressing A sends the ship to the first room of the next level, or to room 77
  and the ending after level 3. The game does not advance until A is pressed.
- **Naming correction.** ShipDeathTimer, ShipDestroyedFlag, ShipDeathEnd and ShipRespawn belong to this
  teleport sequence; ordinary deaths use ShipBreakupFlag.
- **Warp parity.** Odd rooms are shown in nametable $2400 and even rooms in $2000. Choose the warp flip
  count so the target room ends up in its natural nametable (see evidence.json F2). The bonus message
  writes to fixed $2000-nametable addresses.
- **Level-3 end to ending.** This was reached with only a warp to room 74 plus RespawnIndex=2 (S15).
- **High-score entry.** There is none; only the numeric score is kept (S16, unavailable).
