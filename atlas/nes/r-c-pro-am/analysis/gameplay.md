# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

R.C. Pro-Am, NES. Title and Rare 1987 strings plus English Nintendo license screen, exact regional revision unconfirmed. The [NES manual transcription](https://www.world-of-nintendo.com/manuals/nes/rc_pro-am.shtml) suggests B throttle, left/right steering, A weapons and Start pause. [A player's track notes](https://www.videogamesage.com/blogs/entry/1497-rc-pro-am/) suggest 24 courses repeating despite a 32-track expectation. Treated both as hypotheses. Controller arrays confirmed Start from title then Start for one player, B acceleration and steering on course 1. A was pressed without verifying a weapon pickup. Course indices 12 and 23 loaded distinct playable layouts after patching at track conditions. The increment at $BC43 resets the index after 23 and increments $044C. A lap edit on course 24 led to trophies then level 25, consistent with a continuing cycle. Fourth place led to Game Over and a forced high score opened name registration. See [scenarios](scenarios.json), including evidence and snapshot identities. No boss or standalone ending identified.

## Redirect 001

The [edited course 24 runs](redirect/r001-contracts/play.log) confirmed A after release with ammunition and weapon type 2 expends a round and spawns object $16. Finishing with eight set pieces advanced vehicle tier 0 to 1 and rolled to the next cycle. These are artificial scenarios. [Checklist](scenarios.json) contains exact inputs.

## Public title and year

The title screen and [US catalog](https://www.thelegendofnes.com/licensed-games/r-licensed-games) support R.C. Pro-Am. The catalog and [release history](https://en.wikipedia.org/wiki/R.C._Pro-Am) agree on a US NES release in 1988 despite differing months. The 1987 copyright on the title screen is not the release date. The [manual](https://www.world-of-nintendo.com/manuals/nes/rc_pro-am.shtml) describes missile combat. The later [edited scenario](scenarios.json) confirmed a launch and ammunition use. Regional revision of this particular image remains unconfirmed.
