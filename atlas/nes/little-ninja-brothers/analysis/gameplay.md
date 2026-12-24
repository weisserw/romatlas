# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • English Little Ninja Brothers

[Title](d1/choice.png) confirms Culture Brain 1990, RPG and Field Meeting. US labeling also suggested by PRG tail. Revision uncertain. [GameFAQs cheats](https://gamefaqs.gamespot.com/nes/587418-little-ninja-brothers/cheats) suggests reset with Right+A+Select+Start then Start on the map or Select in battles for movement shortcuts. The local $80AE in pair 10 tests $28 == $8D, consistent with this chord, but it remains untested. The listed Japanese ending shortcut was not assumed transferable.

[Routes](scenarios.json) use Start to advance to RPG, A for setup, Down before confirming for password. A advances dialogue and opens the command menu. B backs out. Directional input moved Jack around the world. A/B and directional input exercised action scenes. At the password screen the English ROM compares $0620 against strings at pair 2 $B830 using $B81F. $B73A replaces the first zero with FF. X/Y cursor bytes $04/$05 select column 9 row 2 for END via $B60C. Inserting ASCII ENDING, FULL or SOUND and selecting END with A produced closing dialogue, an overworld start with $0430=50 and $0400=99, or sound test respectively. Only the patched routes are confirmed. Ending uses main state 5, index $30 then scripts $33-$35 (bank 4 directory $B51A). Initial story script 3 starts at $B628. The late script index $22 warns of the Wiz, $2C shops and $2D inns. These are state selectors, not a linear area counter.

## R1 redirects

[Choice RAM](d1/choice.ram) already has $81=6 and seven blink ticks remaining at $0481. Start latched the default RPG route, so later Down only reached [RPG](redirect/r1/meeting2.png). Pair 2 MenuOnMask8Zero_CheckMask48Zero toggles $0480 with mask $30 before Start. At choice, setting $0480=1 instead let MenuOnMenuCountdownFZero_CheckCountdownEZero choose $72=$1F=3. [Event selection](redirect/r1/fieldstep.png) Down then A chose Popping. Five further Down presses then A from there selected Start with a nonempty list at $047B. [Field Meeting](redirect/r1/popping2.png) then [announcement](redirect/r1/eventview2.png) after directional/action inputs, actual contest not confirmed. Artificial ENDING route continued with 56 A presses after end3, reaching [farewell](redirect/r1/end4.png) then [final pose](redirect/r1/end5.png). Full credit roll unconfirmed. Exact routes in scenarios.json, attempts and recovery in [R1](redirect/r1/recovery.md). Repeated menu variations unlikely to discriminate the remaining isolated returns.

## Pass-002

Rechecked saved ending and sound routes. [Closing pose RAM](redirect/r1/end5.ram) matches the entire $23 initializer at $0400..05FF. [Sound RAM](redirect/r1/soundcheck.ram) matches the entire $22 upload at $0600..06FF. See [checks](d2/results.md) for limits. No new route or input changes.

## Redirect-002

After eventview2, five A/Start sequences and directional actions reached [Popping](redirect/r2/contest2.png). Further right and action inputs produced [movement and jumping](redirect/r2/run2.png). [Mixed contexts](redirect/r2/run2-mixed.json) confirm bank 10 under bank 13 on this artificial choice route. See contest2 and run2 in scenarios.json.

## README identification

The local English title and character, location and item names agree with [Nintendo's description of the US version](https://www.nintendo.com/en-gb/Games/NES/Little-Ninja-Brothers-1019693.html) and [the walkthrough](https://gamefaqs.gamespot.com/nes/587418-little-ninja-brothers/faqs/27247). [The Legend of NES](https://www.thelegendofnes.com/licensed-games/l-licensed-games) and [the US NES release list](https://gamefaqs.gamespot.com/nes/916386-nes/faqs/25158) both date the US cartridge to December 1990. The README uses the year only. Nintendo's later download date refers to the Wii U reissue.

## Pass-004 release check

Retained the existing English title and description. [Nintendo](https://www.nintendo.com/en-gb/Games/NES/Little-Ninja-Brothers-1019693.html) confirms the title and characters. [The Legend of NES](https://www.thelegendofnes.com/licensed-games/l-licensed-games) identifies the US C2 cartridge and [Arcade History](https://www.arcade-history.com/game/55304/little-ninja-brothers-model-nes-c2-usa) identifies NES-C2-USA. Both explicitly give December 1990 for the USA. The [GameFAQs overview](https://gamefaqs.gamespot.com/nes/587418-little-ninja-brothers) lists February 1991. The README follows the two cartridge-specific US records and gives just the year.
