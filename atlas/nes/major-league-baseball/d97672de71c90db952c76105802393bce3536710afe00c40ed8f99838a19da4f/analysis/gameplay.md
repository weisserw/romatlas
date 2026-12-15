# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## First pass • Major League Baseball (LJN, NES USA)

1988 [title](d1/title.ppm.png) confirmed. [USA directory CRC A03A422B](https://nesdir.github.io/A03A422B_USA.html) is tentative at revision level. Keep supplied vertical mirroring despite directory differences. [Manual](https://www.world-of-nintendo.com/manuals/nes/major_league_baseball.shtml) sections 1–5 suggest Start/A to accept, D-pad to select, B to cancel, A with direction to pitch or swing. One player chooses both teams and own lineup. Regular, All-Star and World Series modes. No password identified.

[Scenarios](scenarios.json) confirm Start, A, Down to All Star after menu settles, Baltimore vs Boston lineup and MIN vs STL World Series via accelerated demo timer. Start alone did not fill the lineup. A swing produced a displayed 80 mph strike. $010F swaps sides via XOR $11, $0113 increments on becoming $10, $0109/$010A track scores and $0104 is outs. Synthetic home lead after the top of inning 9 shows GAME SET and Start resets. Team names were uninitialized on this shortcut.

## Redirect 1 • concealed preset choices

Confirmed with ordinary controllers on this image. From f240 hold A+B+Select+Start+Down+Left together for four frames, release 140. [Four choices](redirect/r1-overlay/short/fourth.png) now include 1 PLAYER SET and 2 PLAYERS SET. Up wraps to the fourth. Hold port two A+B when accepting it with port one A for [options $3C](redirect/r1-overlay/short/trace.log). Static code predicts preset lineups and both computer-controlled sides after setup. See [review](redirect/r1-overlay/review.md) for code and reachability limits.
