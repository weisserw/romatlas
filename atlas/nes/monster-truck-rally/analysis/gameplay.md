# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 Monster Truck Rally
Title and Nintendo of America license match the US NES [manual](https://www.digitpress.com/library/manuals/nes/Monster%20Truck%20Rally.pdf#page=3), exact revision unknown. The manual's Events choice and multi-event Rally description motivated testing Down then A and selecting the entry below Combo. Manual [driving section](https://www.digitpress.com/library/manuals/nes/Monster%20Truck%20Rally.pdf#page=6) suggests A throttle/shifting and left/right steering. Local results in scenarios.json confirm Start, menu navigation, A selection, rally opening on Hill Climb, track movement and changing gear displays. Track Builder opens a grid. Multiple trucks including computer opponents are configurable. Select exits final results when $07FE=0, A did not. No password, boss or credits path evident. RAM shortcuts and results are separate from natural gameplay.

US release year for the public description follows [NesCartDB](https://nescartdb.com/profile/view/527/monster-truck-rally) and [Arcade History](https://www.arcade-history.com/game/55380/monster-truck-rally-model-nes-lu-usa), which identify NES-LU-USA as a 1991 release. The 1990 copyright on screen predates release.

## R1 redirect
[Artificial visits](scenarios.json) confirm event IDs 1 Drag Race, 5 Sled Pull, 6 Draw Bridge and 7 Donuts. Rally Hill results require A to continue when $07FE=1. Inject nonzero times before early lap completion to avoid division by zero. [Mechanics and evidence](redirect/r1-contract/review.md).
