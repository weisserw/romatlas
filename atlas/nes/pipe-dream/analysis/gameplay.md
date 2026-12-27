# Gameplay research

The US NES version is identified below. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Pipe Dream (NES, USA)
Frame 180 gives title and Nintendo of America license. Coordinator matched PRG DB70A67C and CHR 019F53E8 CRC32 to [NES-4P-USA](https://nescartdb.com/profile/view/2544/pipe-dream), September 1990. No further revision inferred. The [NES review](https://nesjunk.com/2022/04/08/pipe-dream-nes-micro-review/) suggests no fixed ending and B loops after 16. Locally confirmed B wrap with artificial win, plus loop logic at $E170. Game A advances speeds within a level, then increments level ($E13A), also wraps after 16. Credits are in the attract path $80C4, separate from last-life Game Over $E350. No distinct boss progression apparent.
 
Start skips intro and starts play from options. Down selects next item, left/right change choices (allow release delay). A offers levels through 12 directly. B skips level option, starts at level 1 by default. Direction pad moves the placement cursor and A places a queued piece. B held alone did not instantly complete flow countdown in the tests. Track remaining DIST at $0447, WRENCHES at $0441 and level/speed at $0444/$0445. Four clears trigger bonus via $0513 at $C5F4. See scenarios.json for routes and actual results.

## Redirect r1 local tests
[Recipes and results](redirect/r1/review.md). Game C permits level and speed 16 together, grants one wrench and checks mode before distance on loss. Both controllers can play. Select accelerates ordinary play according to TestAcceleration. For the special flag use the held-button transitions in scenarios.json, including Left between B presses so input never goes neutral prematurely. B then sets the freeze flag and Select clears its high bit. No external assumptions needed for these source-derived routes.
