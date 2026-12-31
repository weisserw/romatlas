# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Stinger (NES USA)

Title screen, STINGER trailer and PRG CRC32 C5B0B1AB match the USA listing at [GameHacking](https://gamehacking.org/game/30971). Its P1 lives $38 and invulnerability $56 hypotheses motivated the terminal screen and boss experiments. Confirmed zero lives enables game over and $56 counts down from the edited value. Full protection was not established. No cheat ROM edits. [StrategyWiki walkthrough](https://strategywiki.org/wiki/Stinger/Walkthrough) suggests seven stages, horizontal and vertical mechanics, bell juggling and a watermelon boss. The seventh stage and stage 8 loop, first boss and distinct scrolling modes were independently tested. Bell upgrades, second player and later loops not individually verified.

See [scenarios](scenarios.json) for exact buttons and speedups. Start on a settled title leads to one-player intro. Use directions and A/B in play, Start toggles pause, A+B during rescue skips to next loop. At stage card j, set DD to zero-based layout, DE to display index and E9:EA to one frame. In play, 2B nonzero triggers boss sequence. On stage 7, EC=3 ED=0 enters rescue through the clear handler. These are tested artificial branches only. No external game bytes or maps used.

### Release and README sources

[NesCartDB](https://nescartdb.com/profile/view/722/stinger) and [Nintendo Life](https://www.nintendolife.com/games/nes/stinger) identify Stinger as a 1987 US NES release. Nintendo Life and [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/stinger) describe the two scrolling orientations and shooting bells to change their color and effect. Bell behavior here is sourced externally.
