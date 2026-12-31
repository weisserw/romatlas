# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 English Tecmo Cup Soccer Game

Title and 1992 Nintendo of America notice in [local title](d1/kick.png) support NES English release, exact revision unknown. [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Tecmo-Cup-Soccer-Game-Game-Manual.pdf) suggests directional commands plus A, Continue/password entry and a preliminary league menu. [GameFAQs cheats](https://gamefaqs.gamespot.com/nes/562938-tecmo-cup-soccer-game/cheats) search excerpt suggests Brazil Jr. final and 32-symbol passwords. Direct page inaccessible, some entries concern Japanese versions. Do not assume codes or opponent identity. RAM shortcuts give direct access to the ending without a password.

[Scenario checklist](scenarios.json) and [local notes](investigation.md) supersede guide assumptions. Start skips intro, Start on Kickoff opens the meeting sequence. A advances speech or confirms a highlighted command. After dialogue and advice, wait for a visible cursor, down twice to Start then A in the first meeting. Later league meeting adds L.S. and Member. Use Right to move, A during possession to bring up a command, directions and A to act. Match action alternates animated scenes and command selection. The standings, roster details, password validity and all special techniques remain unverified. $064F selects tournament progress. $03CA=6 and a winning score at $064F=$0F lead to a victory sequence, $063C=$11 in that sequence enters credits. These shortcuts are artificial.

[League play](d1/lateaction.png) and [final kickoff](d1/brazillive.png) confirm the late opponents in the artificial routes. Enter mode 2 first to set $06DC and team state. Clear inherited $05EF before starting from an existing match, as the sprite-zero wait otherwise stalled in two tests. [Continue](d1/continue.png) via Select followed by Start and [A](d1/password.png) opens the memo and enters B.

## US release metadata

The [US instruction booklet](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Tecmo-Cup-Soccer-Game-Game-Manual.pdf) identifies NES-TP-USA, describes match commands and explains that participation raises player levels and abilities. [GameFAQs release details](https://gamefaqs.gamespot.com/nes/562938-tecmo-cup-soccer-game/data) lists Tecmo Cup Soccer Game in the US in 1992. [The Legend of NES](https://www.thelegendofnes.com/licensed-games/t-licensed-games) agrees on title and year but differs on month. Only the year is used. The level progression description comes from the manual. These references support the public description, without establishing a specific dump revision.
