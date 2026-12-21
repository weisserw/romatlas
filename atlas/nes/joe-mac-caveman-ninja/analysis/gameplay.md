# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

The English title and Data East/Elite Systems splash in d1/p180.png identify NES Joe & Mac. Likely USA by password match, exact revision unconfirmed. [GameFAQs USA NES level skip](https://gamefaqs.gamespot.com/nes/563429-joe-and-mac/cheats) describes entering BUNNYEAST as a high score then pressing Select, and DATABUNNY for extra lives. Other platform sections do not apply. The ROM compares these padded names at 7:$9B95 and $9BB9, writes 2 or 1 respectively to $03CA and substitutes display names. Direct RAM testing confirms Select with value 2 advances the stage. Natural high-score entry and value 1 effect untested.

Start from title, press Start again in the abduction scene. One-player ready screen then platform combat. Title also offers Select options. Right plus A/B and release exercises movement and attacks. $04B4 is a 0..9 selector, paired areas and boss phases. Select increments modulo ten via 8:$A53F, bypassing the ending. Normal completion takes 8:$A4DF with $049A zero to $A666 after stage 9. Confirmed congratulations scene via victory branch injection, no natural win claimed. Exact recipes and effective banks in scenarios.json.

## R1 redirect

[Routes](scenarios.json) now include phases 3 and 6 and the second ending scene. Victory at $F3D3 from the saved frame wait plus timer edits at $0651/2 before thresholds $0708 and $0384 exposes THE END then ranking. [Evidence](redirect/r1/ending.log). Static reading source lines 3132 and 20709 show nonzero $03CA resets Lives to 4 before decrement on that path, and only 2 permits Select. Mode one and natural names not tested.

## US release metadata

The English title screen matches Joe & Mac. [GameFAQs US release listing](https://gamefaqs.gamespot.com/nes/563429-joe-and-mac/data) and [Nintendo Life NES listing](https://www.nintendolife.com/games/nes/joe_and_mac) support 1992 for the US NES release. The 1991 splash copyright does not date that release. The [NES-CJ-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/joe_and_mac.shtml) describes rolling stone wheels and returning boomerangs. These are manual descriptions, independent of the observed movement and attacks. The cartridge revision remains unconfirmed.
