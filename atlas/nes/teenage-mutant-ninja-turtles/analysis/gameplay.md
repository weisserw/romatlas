# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1

Boot copyright and title frames [title](d1/title.png), [intro](d1/intro.png) identify Ultra Games / Konami Teenage Mutant Ninja Turtles, 1989, likely US NES, exact revision unconfirmed. [NES walkthrough](https://www.neoseeker.com/teenage-mutant-ninja-turtles/faqs/105318-nes-a.html) suggests left from the first street to the sewer and distinct overhead and side action, a dam, maze, ladders and bosses. This informed left then right/jump/attack tests. No password assumed. Local test results and exact controls are in [scenarios](scenarios.json). $C4C6 samples controller edges into $30 and $F5, held input in $32 and $F7. Start ($10) advances title and opens information in gameplay. $C669 initializes four $80 health slots $77..7A. At frame 520, prior to gameplay initialization, $48 selects zero-based area, $5C=1 requests the $D68D spawn lists, $5C=0 selects $D679. $D302 forces $5D=0 in the sixth area. $1B=5 transfers via $C699/$D289 to the bank 4 ending. These edits test mechanics and do not establish natural transitions.

The first-stage loader initially overwrites room choice. [Later patch](d1/special.py) restores frame 520, sets area, advances three released frames through phase 2, then sets $5C=1 and $5D to side room. For the final chamber set $4F..52 to zero for the 1x1 layout at $F714. [Swimming](d1/stage1681.png), [boss entrance](d1/shredder883.png), [battle](d1/battle1123.png) and [victory dialogue](d1/credits1034.png) confirm these edited states separately. Earlier captures at offsets into that room misframed the action. No natural boss defeat or complete credits claim.

## Redirect R1

The ending dispatch at 4:BB69 uses $3C2. After 30 frames from the D1 ending patch, [advance to stage eight](redirect/r1/traceEnd.py) with cleared local counters to initialize the last page, then shorten the final two-byte hold. [Final message](redirect/r1/holdTrace.png) and [copyright](redirect/r1/after.png) confirm the transition, with [artificial fetch evidence](redirect/r1/traceEnd.log) and [recipe](scenarios.json). No uninterrupted credits or natural completion claimed.

## Public title and release check

The Ultra title in the local copyright frame agrees with the US NES listing for Teenage Mutant Ninja Turtles. [GameFAQs release record](https://gamefaqs.gamespot.com/nes/587689-teenage-mutant-ninja-turtles/data) and [Nintendo Life](https://www.nintendolife.com/games/nes/teenage_mutant_ninja_turtles) both place the US NES release in 1989. The [US manual transcription](https://www.world-of-nintendo.com/manuals/nes/teenage_mutan_ninja_turtl.shtml) describes choosing between the four Turtles on the info screen and each Turtle's weapon. These sources support the public game description, without identifying a cartridge revision or establishing byte roles.
