# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Snake Rattle N Roll

[Title](pass1/menu.png) reads Rare 1989, licensed to Nintendo, iNES MMC1. Tested NTSC. Region and revision unverified. The [NES manual, pp. 3–5](https://www.digitpress.com/library/manuals/nes/Snake%20Rattle%20%27n%20Roll.pdf) describes moving with D-pad, jumping with A and striking/eating with B, building weight to open exits via scales, simultaneous two-player and continues after loss. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/563457-snake-rattle-n-roll/faqs/28738) suggests eleven levels, a rocket shortcut from 1 to 8, ice and a final boss. No shortcut or passwords needed for experiments. The earlier copyright date is insufficient to identify a different build.

[Replay details](scenarios.json). Confirmed Start on the player menu, Select for two simultaneous snakes, Start in play for HOLD, movement and animation with combined A/B. Tested zero-based stage index $AA, including purple level 8, icy 10, boss arena 11 and ending via an artificial boss transition. Weight, rocket warp, continues and a natural victory remain unverified. Ending leads to the Snakes in Space screen. See [ledger](investigation.md) for transfer logic.

## README metadata

The [Nintendo US listing](https://www.nintendo.com/us/whatsnew/nintendo-direct-partner-showcase-features-surprise-releases-and-details-on-new-nintendo-switch-games/) and title screen use Snake Rattle N Roll. [Nintendo Life](https://www.nintendolife.com/games/nes/snake_rattle_n_roll) lists July 1990 in North America and describes the scales. The README year refers to US publication, independent of the title copyright and exact dump revision.
