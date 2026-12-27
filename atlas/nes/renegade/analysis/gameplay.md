# Gameplay research

See the [release record](release.md) for US dating and the distinction between copyright and release years.

## Renegade, NES pass 001

[Title](title.png) and [menu](stage.png) show Taito America 1987 licensed by Nintendo of America. US likely, exact revision uncertain. [Manual](https://www.digitpress.com/library/manuals/nes/Renegade.pdf) pp. 5–7 and [NES walkthrough](https://gamefaqs.gamespot.com/nes/587564-renegade/faqs/23660) informed the tests. Select changes player count, A/B cycle each player's difficulty and Start launches. In fights double-tap direction to run, A punches to right and B attacks behind when facing right. Try A+B jumping, Left+A for a bike kick and Right for speed. [Manual overview](https://frameadvance.net/sources/renegade-nes-manual/) suggests wall pickups and a motorcycle speed item. Specific item, run and hit effects unverified.

[Routes](scenarios.json) confirm the menu, ordinary subway combat and distinct later scenes via edits. The headerless player state in RAM starts at $0700 for player one and $0709 for player two. Stage and room are zero-based. A stage shortcut is visible in code at $D862. Hold pad 2 Left, Down or Up, enter pad 1 directions from $D8B6 ($04 $08 $01 $08 $02 $08 for mission 2) and Start. Untested as input. Patching the destination player record before Start worked and also permits subrooms. Mission 2 room 2 is the motorcycle, mission 4 room $10 the boss. Clearing outstanding enemy counts forces the credits path. The tests do not establish the natural maze solution or defeat the boss by play.
