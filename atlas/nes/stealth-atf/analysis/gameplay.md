# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

The 230-frame [title](p1/title.png) gives Stealth ATF, Activision 1989 and Nintendo of America licensing. English NTSC NES operation is consistent with the US manual. Exact revision unknown.

The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Stealth-ATF-Game-Manual.pdf) suggests Start, Select to change players, Start to confirm, A then Down for takeoff, Select to pause during flight and controller 2 for an enemy. The [manual transcription](https://www.world-of-nintendo.com/manuals/nes/stealth_atf.shtml) describes limited stealth use. A [playthrough description](https://www.youtube.com/watch?v=eWPoayDE7mc) suggests a bonus for undamaged sorties, eight repeating theatres and no ending. These led to the player menu, runway, combat, bonus and wrap tests in [scenarios](scenarios.json). Second pad combat and exact stealth timing remain unverified.

Local findings include a shortcut at CPU $AA05 in PRG pair 6/7. Hold A+Left during the first throttle poll to bypass the runway, tested from the mission briefing. Holding them after this poll is too late. A+Down also reaches side-view runway control. A+B+Right in combat reduced missile stock, Select entered pause. Forced end flags and the zero bogey counter enabled bonus, runway and final-score routes. Mission 9 returns to the Middle East after mission 8 in Southeast Asia, with 20 enemies instead of four. No discrete boss or terminal victory path identified. Credits precede play on the player menu. The last-life report is followed by the title. The mission counter saturates at zero-based $62. Only the wrap at eight was exercised.

## Release identification

[GameFAQs US release listing](https://gamefaqs.gamespot.com/nes/587655-stealth-atf/data) identifies Activision's Stealth ATF as a 1989 US NES release. [MobyGames](https://www.mobygames.com/game/22107/stealth-atf/) corroborates the year, cockpit view and missile evasion feature. The public description omits precise timing and use limits.
