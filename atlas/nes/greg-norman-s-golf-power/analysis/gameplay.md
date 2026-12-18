# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Greg Norman’s Golf Power

Title roll and copyright confirm Virgin / Gremlin, 1992. Coordinator reports matching PRG CRC32 1352F1B9 in [NESCartDB](https://nescartdb.com/profile/view/519/greg-normans-golf-power), consistent with USA. Revision unverified. [GameHacking](https://gamehacking.org/game/29752) supplied a tentative player-one shot address via coordinator. Locally the four $0318/$0342/$036C/$0396 arrays are cleared over 18 holes at $DFFF, and $0318 rose to 1 during first flight. [Controls reference](https://everygolfgame.com/video-games/greg-norman-s-golf-power/) supplied by coordinator. The tested recipes below are from local frames, controller tests and program analysis.

Use NES buttons arrays as in [scenarios](scenarios.json). Start after title release enters the menu. Default practice/amateur/USA, Start begins preprocessing. From choice, Up then Right, Up onto Designer and A opens the editor. It has per-hole tools, terrain, clear, default, quit and test. Cursor and buttons exercised. No editor persistence tested. The practice route reaches a course overview, distance, aiming, timed swing and flight. Repeated A presses around aim initiated flight. Exact power timing unresolved. Results and hole 18 reached with debugger shortcuts only, ranking is synthetic.

$03AE is the zero-based hole. During preview setup $FDDF onward, $0798 holds the requested hole. Previews count down from 17 before $FE4A restores $0798. The shortcut changes the counter mid-preview and bypasses population of some earlier statistics. It suffices to exercise a different course layout. No regular-play score, save validity or separate credits claimed. No boss mechanic apparent. Additional work should target menu lists or finishing logic directly if required.

### Redirect 1

[Extended final results](redirect/r1-contracts/next.py) reached the [scorecard](redirect/r1-contracts/advance.png) after A and returned to the [menu](redirect/r1-contracts/return.png) after Start. The $B552 delay counts 200 display-ready waits. Use [the extended route](scenarios.json) from after. Reused artificial practice setup, no new mutations or natural completion claim. No distinct credits after this route.
