# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Thundercade, pass 001

Title at [frame 903](d1/ready.png) identifies American Sammy and Nintendo of America. Likely US NES, revision unknown. [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Thundercade-Game-Manual.pdf#page=5) suggests Select for simultaneous two-player, Start to begin or pause, B cannon, A bomb and directional steering. Locally tested those inputs, including two players (P1 driven) and pause bit 7 of $AA. Start at title first opens the choice screen. Wait before confirming. [Player account](https://www.videogamesage.com/blogs/entry/1487-thundercade/) suggests bonus B after a rapid boss defeat. Natural pickup unverified. $0480 bit 5 enters bonus branch D079. The stage loader D602 takes $AE from D5F1 and resets both event cursors. Try $2E or $58 at Continue. $AA bit 1 requests the explosion and ending. Coordinator supplied a [delayed credits lead](https://www.youtube.com/watch?v=EpmrPR2DzfA). C5CB confirms nested FF countdown, about 65k task yields, with later sprite display after acceleration. Exact unpatched wait not measured. See [routes](scenarios.json). C922 and C6CD also provide a secret menu and checkpoint option by static analysis, but the title input conditions around C831 remain untested.

## Redirect 001

[Confirmed input route](redirect/r1-title/results.md) on this ROM from cold, no edits. Neutral 8795 frames, B 12, neutral 95, B 4, neutral 90, A 1, neutral 36. [TEST MENU](redirect/r1-title/testmenu.png) accepts Down 6, Start 3, neutral 8, Down 3, neutral 9, Start 3 for checkpoint $58. Neutral 8, B 90, B+Up 3 reaches [combat](redirect/r1-title/natural58.png). NO HIT GAME simply returned to title in this test. Artificial defense retirement separately verified the ending request. See [scenarios](scenarios.json).

## Release identification

The title screen and North American credits agree with the US NES release of Thundercade. [NesCartDB](https://nescartdb.com/profile/view/398/thundercade) and [Arcade History](https://www.arcade-history.com/game/55733/thundercade-model-nes-ud-usa) give 1989. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Thundercade-Game-Manual.pdf) and [MobyGames](https://www.mobygames.com/game/34370/thundercade/) describe the motorcycle's sidecars and bomber support. This identifies the release for the public description without inferring a cartridge revision.
