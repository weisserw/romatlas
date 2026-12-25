# Gameplay research

Research status through pass-003 appears below. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 Ninja Kid
[Title](d1/title.png) shows Bandai 1986 and Nintendo of America, likely US, revision uncertain. [NES Ninja description](https://nesninja.com/game/nes/ninja-kid/about) suggests mission doors may lead to towers and scrolls at a hut unlock fortresses. [Hoz's map 9 report](https://hoz14nes.wordpress.com/2018/05/24/ninja-kid/) suggests ten-object goals and a boss loop after eight maps. Tested locally in [routes](scenarios.json). Start edge ($EB bit 4), direction moves every other map tick, right+A+B and left+B exercised jumping/movement and firing. Map collision reads $061C using high coordinate nibbles, $57 X and $59 Y. Natural black marker contact starts stage $10. $1D map index masked to 15 for layouts and 7 for bosses. Artificial M8 victory advanced to M9. Scroll acquisition, tower entrance by door and unaided completion untested. No independent evidence of a credits screen.

## US edition and public description

The [Nintendo game list, NES section](https://www.digitpress.com/lists/nintendo_oldgames.pdf#page=51) and [US release listing](https://gamefaqs.gamespot.com/nes/587491-ninja-kid/data) agree on Bandai's Ninja Kid in October 1986. The [US manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Ninja-Kid-Game-Manual.pdf) describes directional flight on a kite with a ten-demon goal. This describes the published game and does not establish an exact cartridge revision or a successful local mission clear.
