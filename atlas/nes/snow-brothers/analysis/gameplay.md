# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, Snow Bros. (Capcom USA 1991 title screen, revision uncertain)

[GameMite](https://www.gamemite.com/games/snow-bros/cheats/) suggests Up + Select + B then Start, horizontal ±1 and vertical ±10. [GameFAQs](https://gamefaqs.gamespot.com/nes/587632-snow-brothers/cheats) search snippets mix platforms, including single-snowball bill bonuses. Neither is ROM evidence. The chord with or before Start showed player selection here. One player confirmed with Start, then Start during story skipped to Floor 01. Try direction, A and B to jump and shoot snow at enemies. $73 selects the floor at initialization. Fixed $DBC9 gives linear 0..49 then FF, followed by shorter courses ending at extra maps 50..52. See scenarios.json for tested routes and limits.

RAM contract confirmed by alternate course $754=3, $73=14, map $34 with countdown, plus ordinary map 0, stages 9, 26, 39, 49, simultaneous two-player HUD, rescue and initial PLAN credit. See [routes](scenarios.json). Boss victory itself bypassed.

The US manual calls the game [Snow Brothers](https://www.world-of-nintendo.com/manuals/nes/snow_brothers.shtml). [NesCartDB](https://nescartdb.com/profile/view/1258/snow-brothers) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587632-snow-brothers/data) date Capcom's US release to November 1991. The manual describes rolling snow-covered enemies into others.
