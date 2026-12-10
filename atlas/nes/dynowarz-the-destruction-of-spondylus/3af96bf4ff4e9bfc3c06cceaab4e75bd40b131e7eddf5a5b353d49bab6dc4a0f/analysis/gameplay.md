# Gameplay research

Game identified from the local title screen: "DYNOWARZ - Destruction of Spondylus",
(c) Bandai 1989, licensed by Nintendo of America (NTSC, iNES mapper 1 / MMC1,
128 KiB PRG + 128 KiB CHR). Title menu: START / PASS WORD.

## External sources (round 1)
- Web search "Dynowarz NES passwords stages" found no usable password list; only a stub
  TCRF page (https://new.tcrf.net/Dynowarz:_The_Destruction_of_Spondylus). No external
  facts are relied on; everything below is locally confirmed unless marked.

## Locally confirmed (round 1)
- Controls: the NES debugger input must be sent as `{"buttons":[...],"port":1}` (see
  toolkit issue TK-001). Start on the title begins stage 1.
- Joypad: $4016 read loop at $CA25 (fixed bank) builds held buttons in $12; $61 previous,
  $D6 newly pressed. NMI handler at $C982 skips polling while $BB|$BC != 0.
- Main flow (fixed bank $C0D6..$C11F): select 16K PRG bank 3 and JSR $8000 (title/menu);
  X=0 -> $C122 (new game, $84=1), else $C126 (password path). Then per scene: $C309
  (scene init, reads table $FCE8 indexed by $84-1), $C25A, loop JSR $C6FA until $B6 != 0.
  $B6=1 -> $C15B (game over / password screen), $B6=2 -> next scene, other -> bank 3
  $8014 (hypothesis: ending).
- RAM $84 = 1-based scene index (29 entries in pointer table $FCE8 -> 9-byte records
  $FD22..$FE26). Scenes come in groups of four per stage: on-foot section, Cyborgasaurus
  (robot dinosaur) section, a further dino section and a boss; "ST n" HUD shows the stage.
  Observed: scene 1 = ST1 on-foot lab, 2 = ST1 dino, 4 = ST1 boss (blue dino), 6 = ST2,
  28 = ST7 dino. Scene 29 showed a GAME OVER / PASS WORD 6425 screen after 120 frames of
  scripted inputs (player died; not a claim about scene 29's content).
- RAM shortcut recipe (artificial): from the title snapshot hold Start 2 frames, release,
  emulator.run_until PC=$C0EA, write $84=<scene>, continue. Verified to load every scene
  1..29 (PC reached $C0EA in all; HUD/screens differ per scene).

## Round 2 redirect (r02-a): boss / ending RAM contract (confirmed against this ROM, artificial)

- Stages are 1-5, 6-9, 10-13, ..., 26-29; the last scene of each stage (5, 9, ..., 29) is a
  fixed-screen series of rooms selected by CameraX+1 ($5A). The boss core (kind $18, sprite set
  $19, health 50 at +$0A) is in the last room (scene 5: room 3; scene 29: room 8).
- Entering those scenes by the $84 patch needs the walk-in arm a natural transition sets:
  $0490=3, $0491=0, $0492=0 (otherwise the player falls into the start pit -> game over).
- To spawn the boss room directly: run_until PC=$C55A (SpawnInitialObjects) and write $5A=room.
- After the boss dies (BossDefeated $A3=1) the room-0 pit and Left-warps at X tile 0 lead back to
  the previous dino scene; its exit zone ends the stage (scene 5 -> 6 with a PASS WORD screen) or,
  after scene 29, runs the ending (SceneExitCode 3) -> staff credits.
- Scripts: analysis/redirect/r02-a/boss.py, boss_hit.py, boss_exit.py (S-007, S-014).
