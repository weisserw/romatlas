# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Rally Bike

English title, Romstar 1990, Nintendo of America license, mapper 2, NTSC debugger. US version consistent, revision not established. The [manual](https://www.digitpress.com/library/manuals/nes/Rally%20Bike.pdf) suggests Select to switch player count and Start to begin. The [NES overview](https://vgmpf.com/Wiki/index.php?title=Rally_Bike_%28NES%29) suggests Up+A and Down+B, steering, parts, helicopter drops and a course difference from arcade. These guided experiments only.

[Scenarios](scenarios.json) confirm Start from frame 28, Select toggles $036C, steering and speed changes under combined controls, pause via Start, parts selection via vertical direction and A, six page indices including bonus on 3. First qualifying target 30. Steering, speed, gas, rank, parts and racing opponents are visible. Individual modifier effects and helicopter pickup interactions unverified. No password assumed. Course names and arcade route not mapped onto this cartridge. No evidence for bosses or a separate credits roll. See [notes](d1/notes.md) for final result, bonus route and working shortcuts.

The [US cartridge record](https://www.arcade-history.com/game/55484/rally-bike-model-nes-li-usa) and [licensed games index](https://www.thelegendofnes.com/licensed-games/r-licensed-games) agree on a 1990 US NES release. The title screen matches Rally Bike and Romstar. The README uses the manual's refueling mechanic and the observed qualifying rank.

## Round 1 redirect

[Additional scenarios](scenarios.json) cover active play on pages 1, 2 and 4 via $03A6 countdown. Clearing four music-active flags after the ending tally and again during GAME OVER reached the title. [Evidence](redirect/r1-display/handoff.md). Artificial shortcuts bypass duration, no separate credits transition found.
