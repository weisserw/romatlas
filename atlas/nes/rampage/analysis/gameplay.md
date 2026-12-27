# Gameplay research

## Final identification

Rampage is an arcade action game released in the US for NES in 1988. The [US cartridge record](https://nescartdb.com/profile/view/619/rampage) matches all three CRCs below, rechecked against the input excluding the header. The [NES controls and character descriptions](https://www.consoleclassix.com/nes/rampage.html) and [NES review](https://www.nintendolife.com/reviews/2009/07/rampage_retro) describe George and Lizzie climbing and punching down buildings. The recorded San Jose session confirms movement, climbing and attacking. Use the matching US cartridge record for the release year.

## Pass 001 • Rampage

English title [frame 67](pass1/title.png), Data East USA 1988, iNES mapper 4 NTSC session. Coordinator matched NES-RP-USA, December 1988 via https://nescartdb.com/profile/view/619/rampage (CRC32 PRG 99344ACD, CHR 5CC46B14, combined 263AC8A0). No further revision inferred.

[Manual](https://www.digitpress.com/library/manuals/nes/Rampage.pdf#page=3) and [controls](https://www.consoleclassix.com/nes/rampage.html) suggest A punch/grab, B jump, directions for movement, Start select/pause, second controller B joins or B continues after death (join/continue unverified). [GameFAQs](https://gamefaqs.gamespot.com/nes/587557-rampage/cheats) and [GameMite](https://www.gamemite.com/games/rampage/cheats/) suggest P1 Select+B with P2 B on title. Confirmed simultaneous hold then release works before Start and mutant selection. $F60D uses up/down on decimal digit, left/right toggle, A or Start confirms. $C3BE combines two places and computes 1-based day $B4, 1-based weekday $B5, zero-based week $B6. Only debugger shortcut tested for 128, beyond normal two places.

San Jose card explicitly names 128 days. Natural movement, attacking, jumping and climbing in San Jose, artificial Toronto and Los Angeles, weekly Search Bonus, US map, Congratulations and staff roll in [scenarios](scenarios.json). $C1CB checks day 128, $F931 cycles seven staff pages, $C47B wraps to day 1. $C1EE sets bonus mode after weekday 7. No dedicated boss screen indicated by that loop. No presumption that natural play reached these transitions.

Later checks supersede the untested join note. P2 B brought a second score and mutant, Start paused and resumed. Clearing player one activation artificially yielded CONTINUE. B dismissed the countdown and shortening $0579/$057A on the alternative branch led to title.
