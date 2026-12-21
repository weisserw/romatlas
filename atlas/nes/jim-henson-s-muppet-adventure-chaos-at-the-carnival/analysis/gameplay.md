# Gameplay research

Game: Muppet Adventure: Chaos at the Carnival (NES, Hi Tech Expressions / Mind's Eye
Technology, 1990, US). The ROM's identity is confirmed locally by its in-ROM credits text
and the observed title/credits screens. Header: MMC1, 8x16 KiB PRG, CHR RAM.

## Sources (round 1, gathered by a research subagent; external facts are unconfirmed hypotheses)
- [M] US manual scan (text): https://archive.org/download/NESManuals/Muppet%20Adventure%20-%20Chaos%20at%20the%20Carnival%20%28USA%29_text.pdf
- [T] https://takeontheneslibrary.com/tag/jim/
- [A] https://almarsguides.com/retro/walkthroughs/nes/games/muppetadventurechaosatthecarnival/misc/controls/
- [AR] https://almarsguides.com/retro/walkthroughs/nes/games/MuppetAdventureChaosattheCarnival/ActionReplay/
- [GG] https://almarsguides.com/retro/walkthroughs/nes/games/MuppetAdventureChaosattheCarnival/GameGenie/
- [W] https://en.wikipedia.org/wiki/Muppet_Adventure:_Chaos_at_the_Carnival
- [DC] https://datacrystal.tcrf.net/wiki/Muppet_Adventure:_Chaos_at_the_Carnival
- GameFAQs and TV Tropes refused automated fetches (HTTP 403).

## Sourced facts (hypotheses unless marked confirmed)
- Structure: four rides playable in any order from the select menu. Each awards a key. Four keys open the
  Grumpasaurus Cave final stage, with the Grumpasaurus and Dr. Grump as bosses, then the ending [M][T][W].
- Controls: Start begins. On the ride select screen, Up/Down choose and Start enters [M][A]. River: Left/Right steer,
  Down speeds up, Up slows down. Car: the D-pad turns and A accelerates. Space: the D-pad turns, A thrusts and B shoots.
  Maze: the D-pad moves and B throws. Cave: Right moves, B jumps, and A with Up or Down waves the feather [M][T].
- No password system or continues were found, and no debug mode [T][M]. Uncertain.
- Action Replay RAM notes [AR]:
  - $0019: stage index, and $0019=04 at ride select starts the final stage.
  - $0031: Power.
  - $0032/$0033: Rides (lives) as ones and tens digits.
  - $002A-$0030: score digits.
  - $02D4=08: invincibility.
  - $02EB=01: Dr. Grump dies in one hit.
  - $03F1=3A: Kermit stops falling at the Grumpasaurus.
- Game Genie SZKANZVG: infinite Power [GG].

## Local confirmation (round 1)
- Confirmed: $0019 holds the ride-select cursor (0 river, 1 car, 2 space, 3 maze). Writing 4 at the select screen
  enters the final cave stage. That entry is artificial, scenario S7.
- Confirmed: power is at $0031, and the game starts with Rides $32/$33 = 0/1, which displays as 10.
- Confirmed: Start does not skip the NEWS FLASH text crawl. It takes about 1650 frames after power-on, and then
  'PRESS START' leads to ride select.
- Stage bank contexts observed:

  | Stage | PRG banks |
  |---|---|
  | River | [12,13,14,15] |
  | Car | [4,5,14,15] |
  | Maze | [6,7,14,15] |
  | Space | [8,9,14,15] |
  | Final cave | [10,11,14,15] |
  | Boot, menus and intro | [0,1,14,15] |
  | CHR loader | [2,3,14,15] |

- The river stage stalled after about 3000 frames of random steering (lead L006).
- Routes and snapshots: analysis/scenarios.json and analysis/evidence/round-1/snap_*.json. The snapshots are
  same-build only.

## Local confirmation (round 1 redirect, attempt r1-a; all artificial state edits, see analysis/scenarios.json R1-*)
- Input must be sent as `emulator.input {"buttons":[...]}` (TK-005).
- Car: D-pad rotates the car (8 headings, objWorkC $02B1 & 7, 2 = east) and A accelerates. The course is pages/spawn groups 0..$99 ($0211 / $02DA); group $97 holds the goal object. Reaching it awards the car key (bit 1) and shows "YOU FOUND THE KEY FOR THIS RIDE".
- River: the key object (type 9) is in spawn group 31; writing $0211=30 and steering down reaches it. This confirms the river key bit 0.
- With keysCollected $1A=$0F, ride select shows a fifth entry, "DR. GRUMP", and enters the cave. This confirms [M]/[W].
- Cave rooms are linear (exit table: room n -> n+1). Room 26 holds the Grumpasaurus (push boss, type 2). Room 29 (CAVE_ARENA_GROUP $1D) starts the arena with Dr. Grump (type 17).
- $02EB = caveBossHits, starting at 4; the AR note "$02EB=01 one hit" is consistent. A hit is flagged in objWorkA+2 $0253.
- Ending: the boss retreats, Kermit walks in and Miss Piggy (flyer type 16) descends. After a 255-frame wait, any button gives stageIndex 6, the "OH THANK YOU!" screen and then the credits.
- Space: screen $1E (30) spawns the station boss (type 16) once $02E0 >= 10.
- Maze: setting final level $1E alone did not finish the stage (layout not reloaded).

## Round 2 disassembly observations (tested on this ROM)
- Space Ride clear. Starting from analysis/redirect/r1-a/evidence/space_screen30.json, the run cycled held inputs (right+A, right+B, up+A, and so on) every 12 frames for 600 frames. The stage cleared, `keys` ($1A) went from 0 to 4, mode $01 became 19, and the "YOU FOUND THE KEY FOR THIS RIDE" screen appeared (analysis/disasm-r2/evidence/r2-space-screen30_end.png). The snapshot itself comes from the artificial screen edit, so this shows the clear path executes; it does not show natural reachability.
- The other stages, played for 600 frames with the same input cycle, gave ordinary play and no milestone. River progressed to spawn group 2.

## Round 2 redirect observations (attempt r2-a; tested on this ROM, see analysis/scenarios.json R2R-*)
- **Correction to the round-1 "Start does not skip the NEWS FLASH" note.** With `emulator.input {"buttons":["start"]}` held from power-on, the crawl (modeStep 8) ends after its first character (step 9 at frame 468 vs. step 8 starting at frame 914 with no input) and ride select is reached at frame ~518. Pressing Start in 30-frame pulses also works. The round-1 test probably used the ignored button/pressed input form (TK-005). Evidence: analysis/redirect/r2-a/evidence/exp_news.json.
- **Maze final level and key (artificial).** Writing spawnGroup $0211=$1D plus mazeLevelClear $02DA=1 during play makes the level controller run its own screen transition to level $1E (30). Touching its three items (player moved onto each item) runs Maze_FinishStage: keysCollected bit 3 ($08), victory music, then the key screen (gameMode 19). Item cells on level 30: (x,y) = (28,56), (8,24), (108,24) in objXPos/objYPos units.
- **Space chargers** hover 256 frames (not the 120 the code loads): confirmed at runtime from an artificial snapshot.
- **Push boss** (cave room 26): after a strike it slides right; past world X $C0 it falls off the ledge (state 9) and is gone (state 11). The strike was forced by a state write; a natural strike was not produced.
