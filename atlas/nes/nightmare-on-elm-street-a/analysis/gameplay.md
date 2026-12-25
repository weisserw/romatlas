# Gameplay research

At initialization, no research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## A Nightmare on Elm Street, NES, likely USA

ROM title and LJN / Rare credits in page 0, revision not independently established. [GameMite](https://www.gamemite.com/games/a-nightmare-on-elm-street/cheats/) suggested Up at unlocked doors, three opening houses and last school. Tested Up held alone over a doorway for 16 character updates ($C97A–C9F1), with $06F7*7+$06EA indexing door order. $06F7=2 unlocks door 1 first. $06EA=3 and 6 at entry produced forest and school imagery. [Quiver port notes](https://quiverlauncher.com/apps/a-nightmare-on-elm-street-a-nightmare-on-elm-street-recompiled) suggested boss HP $0113, consistent with arena state and $9FDE test. No HP cheat used.

Start then Start selects solo. Menu down/up, directional movement, combined A+B jump/attack trials, bones, sleep and dream encounter documented in [scenarios](scenarios.json). Multiplayer, exact individual attack mapping and progression by clearing every room untested. No password required for RAM shortcuts. $8869 schedules a one-shot scene by setting $26:$27 and clearing $1F before $887F, enabling direct encounter and finale trials.

Pass-001 source review links A to the airborne transition and B to the attack path in IdleInput and MovingInput. CycleForm checks Select during dreams. ReadMenu accepts A, B or Start. These are static findings in commentary/source/game.asm, separate from the recorded controller trials.

## Release identification

The in-game title and credits agree with [Nintendo Life](https://www.nintendolife.com/games/nes/a_nightmare_on_elm_street) and [MobyGames US release data](https://www.mobygames.com/game/44868/a-nightmare-on-elm-street/releases/) for the 1990 US NES release of A Nightmare on Elm Street. The [game description](https://www.mobygames.com/game/44868/a-nightmare-on-elm-street/) documents the bone collection and high school furnace objective. The published four-player option was not exercised in this analysis. No particular cartridge revision is inferred from the release year.
