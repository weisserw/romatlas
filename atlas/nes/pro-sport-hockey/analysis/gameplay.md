# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1
Title, $1FFF0 and copyright identify Pro Sport Hockey (1993 Jaleco, NES English, NTSC debugger, revision unconfirmed). [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/pro-sport-hockey) suggested the Super Cup round robin and offense/defense training in the NES version. Mode list, league grid and training choice confirmed here. Avoid SNES season assumptions. Start at frame 1097, A to confirm, down for menu selection, Start to pause in live play. Tested movement with both face buttons, precise assignments unresolved. Super Cup supports a password screen, no external passwords tested. See scenarios.json for clean replay and the artificial clock, win and tournament shortcuts to the Chicago champion presentation. No literal levels or bosses evident.

Round 2 artificial continuation reached scene 36 congratulations and returned to scene 32. See scenarios.json and terminal2.py. No separate credits established.

## US cartridge identification

The local PRG and CHR payload has CRC32 41F9E0AA. The [cartridge listing](https://gamehacking.org/system/nes/p/4) matches it to Pro Sport Hockey, NES-S5-USA. [GameFAQs release information](https://gamefaqs.gamespot.com/snes/588591-pro-sport-hockey/data) lists the US NES-S5 release in 1993. The [US cartridge description](https://www.arcade-history.com/game/55453/pro-sport-hockey-model-nes-s5-usa) identifies 24 teams and round-robin play. The roster layout and Super Cup grid agree with those features.
