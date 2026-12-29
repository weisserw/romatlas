# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 | Spy Hunter, NES

Local copyright shows Sun Electronics 1987 and Bally Midway 1983. The [title frame](d1/start.png) identifies Spy Hunter with Nintendo of America licensing, consistent with the US NES release. Exact revision unconfirmed.

The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Spy-Hunter-Game-Manual.pdf) suggests weapon selection and A for special weapons, plus A on controller two for pause. The [NES playthrough description](https://www.youtube.com/watch?v=EfEVTwvjWq4) reports a boat ramp, looping roads and no formal ending. These are navigation hints only. Local route branches via $D4A8/$D4B3 fork on X position, $D4CD jumps to another route and $D7BF checks side and course IDs 6, 7 and 8 for transitions. The command parser shows no distinct victory path. No separate boss or credits identified.

Tested in [scenarios](scenarios.json). Start during intro gets the title, release and press again to launch. Up with B, then Up+A+B and steering reached moving traffic and score 45. $81FC tests port two A around a wait loop. $82CC checks Start during driving for truck logic. $B86A gates equipment on held A. With a stock count for each slot, A drove the trail/shot handlers. No manual weapon pickup or pause claimed. Direct script initialization tested later roads and boat combat. No password needed. Game Over reached through reserve depletion.

### Public title and year

The local title and weapon behavior agree with the US NES identification. [Nintendo Life](https://www.nintendolife.com/games/nes/spy_hunter) lists Spy Hunter in 1987 and describes the moving weapons van. [Digital Press](https://www.digitpress.com/video-game-guide/?gameid=5724&mode=GameInfo) corroborates the title and year. The van pickup in the public description comes from the published game description. The RAM-assisted weapon tests establish effects separately.
