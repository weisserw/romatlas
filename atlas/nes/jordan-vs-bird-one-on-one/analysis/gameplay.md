# Gameplay research

See [scenarios](scenarios.json) for tested routes, including the artificial fourth-quarter transition to GAME OVER and the menu.

## Round 1
Jordan vs Bird One on One, English NES. Local Rare/Milton Bradley 1988 screen text and player names agree with the [NES manual, p.4](https://www.digitpress.com/library/manuals/nes/Jordan%20vs%20Bird%20-%20One%20on%20One.pdf#page=4). Revision unverified. Start opens eight choices, Down and Start select the full, target-score or warm-up match, dunk contest, dunk warm-up, Follow the Leader, three-point contest or warm-up. Verified menu order and options 1, 4, 6, 7 routes in scenarios.json. Movement via pad and action-button trials, exact shot timing unverified. Full match clock and period shortcuts reached stats. Three-point timer shortcut switched players. No campaign or password route indicated by this mode list.

The 1988 copyright screen predates the US NES release. [GameFAQs NES release data](https://gamefaqs.gamespot.com/nes/587370-jordan-vs-bird-one-on-one/data) and [MobyGames release history](https://www.mobygames.com/game/4775/jordan-vs-bird-one-on-one/releases/) agree on 1989 for Milton Bradley's US NES edition. The README title follows the [NES manual transcription heading](https://www.world-of-nintendo.com/manuals/nes/jordan_vs_bird_one_on_one.shtml).

Round 1 redirect. Start or Select is tested at statistics and results. With the period shortcut, Start after the statistics wait reached [GAME OVER](redirect/r1/frame0.png), then Start returned to the [menu](redirect/r1/frame1.png). See [recipe](redirect/r1/result.py). Artificial progression only.
