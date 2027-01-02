# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 Tetris 2

The local copyright card and title show Nintendo 1993 and English text. The iNES mapper 4 image ran in the NTSC debugger. Region and revision remain unverified. The [NES game and audio notes](https://www.vgmpf.com/Wiki/index.php?title=Tetris_2_%28NES%29) describe an ending after 80 rounds, two versus modes and an end song after high-speed COM round 15. The [NES review](https://www.honestgamers.com/462/nes/tetris-2/review.html) describes three-color matches and flashing bomb clears. Used these as hypotheses for round-index edits and down/rotation inputs, independent of structural evidence.

[Routes](scenarios.json) confirm Start to accept, Up from title to computer, Down to second controller, Right in speed and round options, gameplay drops and changing formations during A/B, left/right and down sequences. Computer difficulty precedes versus settings. The board and cutscene tests confirm the 80 milestone artificially. Exact rotation directions, specific flash clear conditions, COM win and credits text beyond the TETRIS 2 card remain unverified. No password or distinct boss mode was evident.

## R1 alternate results

[Scenarios](scenarios.json) and [log](redirect/r1-dispatch/comfinal.log) refine the D1 computer route. Full port arrays were necessary in this harness. Frame 927 was still the preview, active play confirmed at 1098. An artificial third win with Level $0E at HI and difficulty 2 produced the [trophy](redirect/r1-dispatch/actor4.png) and [prompt](redirect/r1-dispatch/after.png). The display still said round 05. This confirms the final presentation branch without claiming a natural win, round 15 play, named end song or credits. The initial Start test was during the delay. [Tiles](redirect/r1-dispatch/tiles.png) and [music test](redirect/r1-dispatch/sound.png) ran via requests $8C and $8D. In the C1 source, ReadTitleModifier increments $6584 but ExitTitle routes by demo and PlayMode, and difficulty resets the modifier. Ordinary entry to these tests remains unclear.

## Public game identification

The [US NES catalog](https://gamefaqs.gamespot.com/nes/916386-nes/faqs/25158) lists Tetris 2 under NES-TS-USA in 1993. The [release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=13) agrees. The [NES manual](https://www.retrogames.cz/manualy/NES/Tetris_2_-_NES_-_Manual.pdf) and [game description](https://www.mobygames.com/game/6026/tetris-2/) support the title and falling-block color matching description. The release year describes the US game. This does not identify the precise cartridge revision.
