# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 · Gotcha! The Sport!

English NES release, 1987 title screen ([local capture](pass1/title.ppm)), LJN attribution. Tested as NTSC, exact revision not established. [Manual transcription](https://www.world-of-nintendo.com/manuals/nes/gotcha_the_sport.shtml) suggests Start at title, skill selection, directional scrolling, Zapper interaction and return with the opposing flag. [Game guide](https://gamefaqs.gamespot.com/nes/587316-gotcha-the-sport/faqs/36338) and [game description](https://www.mobygames.com/game/31653/gotcha-the-sport/) suggest three repeating areas and no distinct ending. Used search excerpts as route hypotheses, not ROM evidence.

Port 1 Start and release opens the skill screen, Select advances Beginner to Intermediate, Start accepts. Right advances through the woods. $20 low bits select woods, city, snow (1,2,4), matched captures after $9724 restores the selector, $93F3 chooses CHR, and $9421 normalizes mode. $8CD8 shifts and masks the selector, wrapping zero to 1, while $061C/D advance the decimal round. No separate boss/credits route found. No password needed. Standard controller input does not substitute for the port 2 Zapper. See [experiments](scenarios.json) and [limitations](toolkit-issues.md).

### Release identification

[NesCartDB](https://nescartdb.com/profile/view/1139/gotcha-the-sport) and [MobyGames](https://www.mobygames.com/game/31653/gotcha-the-sport/) agree on the published title Gotcha! The Sport! and 1987 release year. The [US licensed-games list](https://www.thelegendofnes.com/licensed-games/g-licensed-games) also places the US release in 1987. The month differs across sources and is omitted.
