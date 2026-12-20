# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1
Local title and copyright identify Indiana Jones and the Temple of Doom, Tengen NES, 1988. NTSC debugger. Exact cartridge revision uncertain. [Tengen manual](https://www.digitpress.com/library/manuals/nes/Indiana%20Jones%20and%20the%20Temple%20of%20Doom%20%28tengen%29.pdf#page=7) pp.7–8,14 describes 12 waves, Select at intermission hints, secret exits and Warp Wave, interlinked wave 10 and late lava route. Locally verified Start from title, Select at first hint, directional movement with A/B, and patched later environments and win tally. No ordinary clear or warp claimed. See scenarios.json. Room code and wave differ. Mask room with $1F for E14C and keep upper flags for transitions.

Edition clarification. The [local title](title.png) credits Tengen and explicitly says licensed to Mindscape. [NesCartDB](https://nescartdb.com/profile/view/615/indiana-jones-and-the-temple-of-doom) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587356-indiana-jones-and-the-temple-of-doom/data) agree on a 1988 US NES release for the licensed edition. The [Mindscape manual](https://device.report/m/ea77037a13d7e7e14763066d92a4cfc4d58c43cb147496d6b0cf5a3ce18c9f5c.pdf#page=2) describes tilting mine cars to switch tracks and jumping between cars. This feature is sourced separately from local play.

## Redirect 1
[Recipes](scenarios.json) establish a special bridge encounter in $21 via coordinate-change simulation on tile $16. Room $22 ignores the spawn record, using $B3 minus previous column. Transition with previous column $3F then Start produced the [rope climb](redirect/r1/bactive.png). After [victory](redirect/r1/bcount.png), shortened tally returned to [Game Over / Continue](redirect/r1/bpost.png). No separate credits seen on that route. These are artificial visits. Boss identity and ordinary route remain unverified.
