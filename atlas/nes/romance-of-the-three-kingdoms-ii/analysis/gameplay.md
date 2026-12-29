# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, English NES Romance of the Three Kingdoms II

Confirmed by title/II animation, Koei presentation and matching scenario list. Exact revision uncertain. NTSC debugger, port 1. [NES manual scan](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Romance-of-the-Three-Kingdoms-II-Game-Manual.pdf#page=4) suggested scenario selection, zero-player demo and ruler choice. [Monthly turns](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Romance-of-the-Three-Kingdoms-II-Game-Manual.pdf#page=14) informed the province-order experiment. External descriptions only guided inputs. Tested on this image per [scenarios](scenarios.json). Up wraps around scenario menu past load to sixth scenario. A confirms. Choose one player via Up from 0, A selects Cao Pi, left and A to confirm, Up for level 1. Let AI provinces finish. Right and A for Army, then Down three times and A for War. Province 10 blocked invasion. Hire led to roster management instead. No separate bosses identified in this strategy game. Victory script reachable artificially via nested VM continuations, campaign state invalid on that route.

## Round 2 • province 18 route confirmed locally

From r1-orders.snap choose End with Down and A, then Left and A. The next turn gives Zhang Liao's province 18. Army then War opens the map. Use [round2.replay](scenarios.json) for timing including neutral inputs. Down, Down, Left with confirmation attempts targeted province 28. Select Zhang Liao and move to End via Right, Down twice. Gold 100, rice 200. Confirm and appoint the first available successor. After deployment on the eastern edge, accept personal combat, select Zhang Liao and confirm. Tan Xiong agreed. This resolves the earlier war deferral. Same English NES image, no additional guide assumptions.
Tan Xiong won and Zhang Liao was captured after the animated duel (frame 11686).

## US cartridge and release check

The combined PRG and CHR CRC32 F011E490 agrees with [NesCartDB's US cartridge](https://nescartdb.com/profile/view/2866/romance-of-the-three-kingdoms-ii). Its 1991 US NES release year agrees with [MobyGames](https://www.mobygames.com/game/9099/romance-of-the-three-kingdoms-ii/releases/) and the [licensed NES list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=11). The [NESguide description](https://www.youtube.com/watch?v=gF4vmhXg7fA) describes the six starting scenarios, consistent with the scenario menu tested above. The catalog match identifies the release for the public description without inferring a separate revision number.
