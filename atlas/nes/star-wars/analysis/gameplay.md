# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1, JVC/Lucasfilm Star Wars, NES
[Copyright screen](pass1/intro.png) and PRG intro text identify the 1991 game. NTSC toolkit, English, revision uncertain. [AdamL's NES guide](https://gamefaqs.gamespot.com/nes/570604-star-wars/faqs/23781) and [mirror](https://www.neoseeker.com/star-wars/faqs/71833-nes.html) search extracts suggest Start to skip opening, Select for character UI while grounded, A jump, Obi-Wan's cave, Mos Eisley and Imperial computer map. Full page access unreliable. No external flags used. Locally confirmed Start exit from title and opening via $030F bit 4, controller held $0316. See scenarios.json for replay.

[1991 NES playthrough description](https://www.youtube.com/watch?v=mam1oj4pkRE) suggests the trash compactor fight and trench sequence. Local checks show the green liquid room and moving wall at event index $3C, with $031C=$10 selecting special display logic at $84AA. The creature encounter was sampled without verifying a kill. Index $4A yields an overhead trench, $25/$42/$48 distinct cockpit transitions. In the opening desert either Start or Select paused. In the cave Select showed Luke and C-3PO. Index $4C invokes the ceremony, a final score page and THE END. Natural completion, full boss mechanics, alternate endings and any password system remain unverified. The [checklist](scenarios.json) records the stage skip through the game dispatcher, bypassing prior dependent events. Character inventory, music waits and score need not match actual play.

## Public title and release

The English title Star Wars and US NES release year 1991 match [GameFAQs release data](https://gamefaqs.gamespot.com/gamegear/586823-star-wars/data), [MobyGames](https://www.mobygames.com/game/6986/star-wars/) and the [Lucasfilm NES release entry](https://vgmpf.com/Wiki/index.php?title=Star_Wars%3A_Lucasfilm_Games_%28NES%29). The landspeeder and cave routes in [scenarios](scenarios.json) support the feature description. The release year identifies the US publication without asserting an exact dump revision.
