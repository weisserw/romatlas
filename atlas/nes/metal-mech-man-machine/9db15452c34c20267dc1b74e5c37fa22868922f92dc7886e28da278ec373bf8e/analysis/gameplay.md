# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Metal Mech: Man & Machine, NES USA

[Copyright frame](pass1/title.png) shows Jaleco, Sculptured Software, 1990 and Nintendo of America. Headerless CRC32 05378607 matches the [US listing](https://gamehacking.org/game/30281). No separate revision determination.

The [US manual](https://www.digitpress.com/library/manuals/nes/Metal%20Mech%20-%20Man%20%26%20Machine.pdf) describes health plus signs, separate mech/pilot status, cockpit, credits and continue after losing lives beyond level 1. [Walkthrough](https://gamefaqs.gamespot.com/nes/563446-metal-mech-man-and-machine/faqs/58551) and [TAS route description](https://tasvideos.org/2407M) suggest finding a key and exit on foot in stages 1–5. Those objectives and re-entry controls were not independently verified here. No password was needed. These references guided play only.

[Scenarios](scenarios.json) confirm Start on the waiting title, movement, fire, Select+A ejection and Start for cockpit. Hold Down through two menu repeats then A for [credits](pass1/staff5.png). Stages 2–6 were visited through the normal loader with an artificial predecessor index. Level 6 has a distinct airborne pilot, shaft and red chamber. The [victory screen](pass1/final2.png) was reached by staging the final position and clearing the wait condition. No independently verified separate boss or legitimate win route. [Game over](pass1/loss1.png) was forced through the lives sign bit. Do not infer a naturally reachable route from these edits.

The US release was March 1991 per [NesCartDB](https://nescartdb.com/profile/view/752/metal-mech-man-machine) and [MobyGames](https://www.mobygames.com/game/10549/metalmech-man-machine/releases/nes/). The manual and cartridge catalog support the English title Metal Mech: Man & Machine. The title screen year records copyright.

## Redirect r1-contracts

[Room and decision evidence](redirect/r1-contracts/review.md). Setting the sequence to zero on entry to page ($0C,$09) let the dedicated final actor spawn before the victory check. Its type $2C count is $647. The six-hit threshold stops a health refresh and tests for zero. The edited sample still had $FA health. A separate natural defeat sequence was not demonstrated.
