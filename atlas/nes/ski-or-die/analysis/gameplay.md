# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Ski or Die

Frame 180 [copyright](r1/title.png) and [title](r1/menu.png) identify Ultra Games and 1990 copyright. Likely US NES, precise revision unverified. Coordinator reports US release in 1991 per https://www.mobygames.com/game/496/ski-or-die/releases/nes/ and https://www.arcade-history.com/game/55554/ .
The [US manual transcription](https://www.world-of-nintendo.com/manuals/nes/ski_or_die.shtml) (NES-7S-USA) suggests D-pad and A for lodge selections, practice for free play, sign-in before competition, five-event Compete All, and A to start event stages. No password needed for tests. Local confirmation in [scenarios](scenarios.json) and [park](r1/park.png).

Start during title leads through delay to lodge. D-pad moves hand two pixels per frame, A selects Practice. Left/right rotate a 12-heading skier in park, hold A to travel. From the park snapshot turn left 80 frames, release 3, turn right 8, hold A 128, release 2, left 8, A 65, release 2. The final heading change clears the fence at X44 Y127 and enters Snowball Blast. $2D=0..4 maps to snowboard, tubes, aerials, downhill, snowballs. Select in snowboard play reached replay. Aerials need time after starting to see the skier descend. Snowballs enter active phase after countdown. Competition sign-in and all five successive finishes not played manually. Artificial result mode and $9182 show event order 0,4,3,2,1 then FF and hub, confirmed at first and last edges. No separate boss or credits route established for this sports title.

### Redirect r1-tails

[Assisted panel runs](redirect/r1-tails/handoff.md) distinguish wave's phase 9 from the separate timed bonus after the third clear. At the round prompt $59=02 plus a shortened delay and A reaches phase 11 through phase 10. At play $3F=80 selects the failure panels. Both lead to results mode 10. Use emulator.input with a complete buttons array for these routes.
