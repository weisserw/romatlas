# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Harlem Globetrotters

The local [copyright frame](d1/a.png) identifies GameTek, 1990, NES. The English-language [instruction manual](https://www.digitpress.com/library/manuals/nes/Harlem%20Globetrotters.pdf#page=4) describes Select to confirm setup choices, direction to adjust quarter length, and four quarters. The [NES FAQ](https://gamefaqs.gamespot.com/nes/587329-harlem-globetrotters/faqs/17414) suggests directional Select for a trick pass. Revision and exact regional identity are unverified. These sources guided input tests only.

[Recorded routes](scenarios.json) confirm Start at the animated title, Select through computer, Globetrotters, one player, Rookie, and 12-minute quarters. Direction, A, B and Select combinations during play advanced the court scene, without isolating which passes or shots succeeded. The two-controller adapter does not model the manual's Satellite setup. No password route identified. No separate campaign or boss series indicated.

The clock shortcut in [late.py](d1/late.py) from [court](d1/court.snap) reached the quarter statistics, second half, tied overtime and game-over restart. In [the fourth-quarter statistics](d1/end7.png), setting $0584 to 2 gave the Generals two points. The Globetrotters remained at zero. This is artificial progression. The score comparison at $8ED2 branches on a difference regardless of which team led.

### US release and public description

[MobyGames](https://www.mobygames.com/game/33735/harlem-globetrotters/releases/) and [The Legend of NES](https://www.thelegendofnes.com/licensed-games/h-licensed-games) date the US NES release of Harlem Globetrotters to 1991. The earlier copyright year on screen is distinct from the release year. The [GameTek manual](https://www.digitpress.com/library/manuals/nes/Harlem%20Globetrotters.pdf#page=2) lists trick shots and trick passes. These are documented features, independent of whether a particular input test triggered them.
