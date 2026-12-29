# Side Pocket on NES · first pass

The in-ROM trailer, Data East USA title [screen](d1/p1.png), and PRG CRC32 DC4DA5D4 match [Side Pocket USA](https://gamehacking.org/game/30843). Exact revision unconfirmed. Ran mapper 2 NTSC. The [US manual](https://www.digitpress.com/library/manuals/nes/Side%20Pocket.pdf) suggests Select then Start at title, A twice for power and shot, B plus direction for English. Single player requires champion scores and later trick shots. Two players bank for starting order. Training has lessons and practice. No boss objective identified. These expectations drove [routes](scenarios.json).

The title scroll ignored Start on frame 181. Waiting through frame 380 before pressing worked. One Select enters training, two start two-player Pocket and three open 9-ball match setup. Lesson displayed the English menu. In City the first inputs during setup left Stage 01 Ready on screen. Waiting for the dotted line allowed B+Up to switch to FOLLOW and two A presses to break. [Class display](d1/city.png) gives 3100/4100/5100/7100. The RAM hints at GameHacking ($008B turns, $0099/$008D points, $0089 pocket count) were leads only. Local code $D9EC initializes $8B to 5. $DC96 compares $99 to threshold pairs using 2×$047F, writes $0480. $B590 in PRG pair 10/11 increments $047F and checks 4. Thus class IDs run 0..3 and rating 2 unlocks champion handling. No ROM cheat codes used.

Artificial routes exercised World class and the ultra trick table, a simulated successful trick result, winner screen with moving car and City loss. Score and class patches were direct, no claim of naturally beating the game. No credits seen in the sampled victory interval. See [experiment ledger](investigation.md) for stack contracts and [checklist](scenarios.json) for exact commands and captures.

## Static input lead from commentary

Page 5, first class intro. ShowClassIntro initializes the sequence index and CheckIntroSequence advances on a fresh nonzero pad mask. Table $BB7D reads Left, Right, Right, B, Right, Left, B, Left, B, Right, Left, B. Release between presses. Avoid A (dismisses the panel). At the end of the second delay, class zero and index 12 set the whole turn byte to $FF. This is a code reading, untested at runtime. The high A bits of the pad stream and A hold filter do not appear necessary for this sequence.

## Redirect 1 · ordinary intro test

From [City](d1/city.sav) frame 665 the sequence above using two frames held and two released per press produced index 12 by frame 711. With neutral input afterward the turn byte was $FF at frames 937 and 1001. The matched neutral control stayed at five. [Recipe](redirect/r1/intro.py) · [RAM and bank results](redirect/r1/intro.log). No debugger edits. This establishes the award, with no claim of unlimited play.

## US edition and public description

[NesCartDB](https://nescartdb.com/profile/view/949/side-pocket) and the [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf) agree on Side Pocket and the US release year 1987. Months differ, so the public description uses only the year. The US manual linked above describes rotation scoring in Pocket Game. The single-player score targets are visible in the City capture. ShowVictory ends its timed car presentation with a final pose and music stop before returning through AdvanceClass. No separate credits step was identified there.
