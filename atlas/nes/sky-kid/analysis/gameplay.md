# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1
The title at frame 203 confirms Sky Kid, Namco 1986 and Sun Corp licensing for Nintendo of America. Treat as US NES, revision undetermined. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Sky-Kid-Game-Manual.pdf#page=5) and [NES play notes](https://www.nintendoclassics.net/2022/12/sky-kid-average-world-war-i-dogfighting.html) suggested Start, A loop or bomb, B fire, 26 missions including three training missions, bomb pickup by flying low, runway landing and port 2 down-left plus port 1 Start to continue. Local title shows Baron and Baron & Max options. Start after scroll, Up+B on takeoff, Left+B during flight worked. Down+B led to a crash. Pause, multiplayer, bombs, landing and continue remain unverified. FA62 tests port 2 bits 06 before resetting mission. A74A singles out stages 8,16,24 and AB57 singles out 26. ED93 schedules HAPPY ENDING. See scenarios.json for tested routes, including artificial transitions.

The local PRG and CHR combined CRC32 3322105A matches [NesCartDB NES-SY-USA](https://nescartdb.com/profile/view/1078/sky-kid). The US NES release year 1987 is also recorded by [Arcade History](https://www.arcade-history.com/game/55557/).

## Round 1 redirect
[Artificial checks](scenarios.json) supersede the initial button assumptions. On this build A sets bit 80 (shot), B sets 40 (maneuver or bomb release). Held B in earlier routes is not itself evidence of firing. A seeded variant-zero grounded actor led to HAPPY ENDING and accelerated jump completion reached Mission 27 READY, reusing index zero with campaign count one. Natural victory and pickup remain untested. [Research and technical references](redirect/r1-fragments/review.md).

## Round 2
Ordinary Mission 01 flight took Up+A after the card, Left+A and a separate A press. A alone set $54 to $80 with $C219 sampled. Start, release and a second Start entered pause drawing then cleared pause and resumed play. The paused capture falls in the blink cycle with no letters visible. See [route and fetch sets](scenarios.json).
