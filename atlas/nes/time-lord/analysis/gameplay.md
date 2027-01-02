# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

Time Lord (Rare / Milton Bradley). English title and American licensing screen, NTSC debugger, exact retail revision unconfirmed. [DDCecil NES walkthrough](https://gamefaqs.gamespot.com/nes/587705-time-lord/faqs/10450) search excerpts suggest going left first and jump-kicking, collecting five orbs per zone and bosses. Full page inaccessible. [Playthrough description](https://www.youtube.com/watch?v=ihhiKyAvpRw) suggests B tap versus hold for attack versus guard. These guide hypotheses motivated left, B and A input changes. The local briefing independently mentions five orbs. Attack visible, guard and boss sequence unconfirmed.

See [routes](scenarios.json) and d1/*.ppm. Start after the logos advances through briefing. Bank 0 $BF34 translates RAM $065C via $CA73, $BEDE via $CA85 sets briefing. The resulting route is initial lab, England, western town, ship, trenches, then lab again. This ordering follows local selectors and screen captures, not the order of message storage at bank 1 $CB03. Save leap0.snap as the natural replay point for shortcuts. Later environments and the victory screen were visited artificially with imperfect stage HUD. No complete normal playthrough or boss defeat claimed.

## Release check and later experiments

[VGDB](https://www.vgdb.com.br/nes-nintendo-entertainment-system/jogos/time-lord/) lists the US NES release of Time Lord in September 1990. [MobyGames](https://www.mobygames.com/game/13020/time-lord/) corroborates the year, action gameplay, five-orb puzzles and calendar deadline. The earlier copyright text in the image does not establish its retail date. Exact cartridge revision remains uncertain.

[Redirect r1](redirect/r1/review.md) reached the England transition after forcing the pickup tally and the segmented final encounter through victory after camera, spawn and combat state changes. The lab HUD was unreliable. These tests do not demonstrate an unaided victory.

## Round 2 metadata check

The [NesCartDB US cartridge record](https://nescartdb.com/profile/view/1070/time-lord) lists Time Lord for September 1990. The [MobyGames game entry](https://www.mobygames.com/game/13020/time-lord/) also dates the NES release to 1990 and describes the calendar deadline. The public description uses the year only. This check leaves the exact revision open.
