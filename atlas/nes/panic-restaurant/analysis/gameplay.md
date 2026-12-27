# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

Panic Restaurant, English 1992 Taito title, likely North American NES version based on English screens and Nintendo license line. Revision unconfirmed. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Panic-Restaurant-Game-Manual.pdf#page=7) suggests the slot machine and sliding the pan to catch eggs. [Controls reference](https://almarsguides.com/retro/walkthroughs/nes/games/panicrestaurant/misc/controls/) suggests Select exits bonuses. No verified built-in stage code. No external source was used for classification.

Local [routes](scenarios.json) exercise Start, D-pad, A and B through the title, stage menu and street. Stage list runs Appetizer to Dessert. $19 selects the game mode via $F3DA. State 5 initializes a stage, 6 updates play via $60. $94 indexes stages from zero, $DF indexes rooms. $D494 thresholds 2,3,4,5,4,5 are useful for boss attempts. The special check $F48A for (5,6) loads the balloon duel. $19 values 8, 9, 10, 11, 12, 13 decimal test stage clear, intermission, bonus instructions, fishing, egg catch and credits, with $E0 cleared. The ending thank-you comes after the credits. Direct state $16 hex did not reproduce a valid ending. Select exit and reel conditions still need checking. Artificial setups can disrupt HUD and state, especially during a transition.

## R1 reels

$E1 is the credit count incremented by CollectRoomItem. In [artificial visits](scenarios.json) mode 9 with $E0=0 and $E1=3 reached the reels. A spent one credit, B began a spin and Select during the betting phase cleared remaining credit and returned to the stage menu after a delay. See [stopped reels](redirect/r1/spin7.png) and [exit](redirect/r1/exit8.png).

## Release identification

The local English title screen reads Panic Restaurant. [GameFAQs US release details](https://gamefaqs.gamespot.com/nes/587505-panic-restaurant/data) and [NesCartDB](https://nescartdb.com/profile/view/424/panic-restaurant) document the 1992 US NES release. [MobyGames](https://www.mobygames.com/game/32248/panic-restaurant/) describes side-scrolling platform play, Cookie's frying pan and throwable plates. Local play confirmed the pan. The plate description comes from the external game record. This identifies the published game without establishing the revision of the local image.
