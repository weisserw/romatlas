# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Solar Jetman — Hunt for the Golden Warpship, pass 001
The [boot screen](d1/plain.ppm), English menu and ROM credits identify the Rare/Tradewest NES title. The [NES-LJ-USA manual transcript](https://www.world-of-nintendo.com/manuals/nes/solar_jetman.shtml) matches the menu, password behavior and NTSC run. Exact regional revision unconfirmed.

The manual suggests A fires and B thrusts, left/right rotate, Up drops shields and Down raises them, Start pauses, Select modifies weapons/thrust or shows an acquired map when paused. Gather fuel to access a warp, assemble pieces across twelve worlds, then play a final challenge. The [manual password page](https://www.gamingalexandria.com/highquality/NES/Solar%20Jetman/Solar%20Jetman%20-%20Manual.pdf#page=13) suggests Select to choose Continue, left/right to move, up/down to edit. [NESWorld](https://www.nesworld.com/index.php?page=solar-jetman) reports a repeated-Q shortcut, untested here.

[Scenarios](scenarios.json) confirm the title route, password editing, landing, pod movement and pause/resume. Optional equipment and isolated button effects remain unconfirmed. For fast replay use f1496.snap, with port 1 buttons explicitly set after each restore. RAM $3B is zero-based at the landing prompt. Assisted tests reached later terrain, the shop, a timed bonus course, the golden ship, failure and credits. These tests do not establish normal passage through a warp, a purchased upgrade or a win.

## Redirect 1
[Final encounter](redirect/r1-switch/review.md) tested by assisted last-checkpoint approach, firing and moving with active $B7 actors and triggering the ending by clearing both actor and population slots. [Scenarios](scenarios.json) r1-approach and r1-win supersede the practical shortcut deferral. No conventional victory claimed.
