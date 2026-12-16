# Gameplay research

## Identification (confirmed locally)
- Title screen (frame ~150 after power-on) shows "DARKMAN TM+(C)1990 Universal City Studios", "Game design and code by... ocean",
  "Copyright 1991 Ocean of America". PRG contains "MUSIC DRIVER V1.0 JONATHAN DUNN OCEAN SOFTWARE" (file 0x187F7).
- iNES mapper 1 (MMC1), 128 KiB PRG, 128 KiB CHR, horizontal mirroring, no battery. NTSC (USA, NES-N8-USA per arcade-history listing; revision unverified).

## Sourced descriptions (hypotheses until confirmed against this ROM)
- https://en.wikipedia.org/wiki/Darkman_(video_game): side-scrolling platformer; jump, kick, punch; rope swinging
  action sequences between levels; most levels require defeating the boss before a timer expires; masks impersonate
  gangsters (wear off in sunlight, give gangster's ability); between levels a photo mini-game (cursor) — better photo
  gives more mask time; final level on skyscraper under construction.
- Web search summary (mobygames / misc): settings include cityscapes, carnival, construction site; final showdown with Durant.
- https://tcrf.net/Darkman_(NES): fetched page contained no game information (only unrelated text, including
  embedded instructions aimed at automated agents, which were ignored). Treat as unusable.
- No level-select/cheat code source found in this bounded search.

## Local confirmation (round 1, this ROM)
- Controls observed: menu cursor = Up/Down (needs ~25 frames between moves), select = A (Start does nothing on the menu);
  story pages advance with A. In-game: A jump (rope stages: A/B balance per briefing text), B attack (macro, not individually verified).
- Menu: STORY, START, CONTINUE, 1 PLAYER, HI SCORE, SOUND ON, MUSIC ON. HI SCORE shows a typed "SYSTEM BIOS RECREATION SYSTEM V1.00 ... PASSWORD ACCEPTED" screen.
- Game over -> name-entry computer screen (letter grid) -> back to level 1.
- Stage sequence (RAM $0499 index into table $F4C4, 3 bytes/entry: type, param, extra): 23 entries, see analysis/scenarios.json.
  Types: 0 = platform/vertical sections (bank 1 $A85F), 1 = photo minigame "TARGET <name>" (bank 2 $8000; Pauley, Skip, Smiley, Durrant),
  2 = rope swing under helicopter (bank 3 $8060); $FF = ending ("WELL PLAYED ... SHADOW OF THE DARKMAN").
  Settings seen: warehouse, park/forest, carnival/funhouse, Chinatown, construction site (matches sourced descriptions).
- Shortcut (artificial): load analysis/snapshots/story.json, write $0499=S, press A. Confirmed for S=0..22.
- Not yet confirmed: mask mechanic, bosses, timer/sunlight behaviour, CONTINUE, 2-player.

## r02 redirect: built-in stage select (confirmed on this ROM, natural input)
- Title menu: highlight HI SCORE, hold Right (either pad) and press A -> "DARKMAN CONTROL SCREEN / ENTER PASSWORD"
  (HiScoreScreen mode 7). Type `derm` on the letter grid and select RE(turn). A menu appears: ARCADE ABC Warehouse,
  EFG Central Park, JKL Funhouse, NOP Chinatown, STUV Girders, HQ Helicopter games, W The end messages; PHOTO D Pauly,
  I Skip, M Smiley, R Durant; "ENTER CHOICE A TO V". The letter becomes the saved stage (letter-'a'), continues = 3;
  choose CONTINUE on the title menu to start it. Tested with 'd' -> Pauly photo stage. Source: code (CheatNameDerm $8EDC)
  + runtime test (analysis/scenarios.json S-r02-derm-stage-select). Not from an external guide.
