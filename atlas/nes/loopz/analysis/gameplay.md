# Gameplay research

Initial state before round 1 — no prior gameplay research.

## Round 1 · Loopz

Title frame, country/license text, Mindscape, Audiogenic 1990, design/programming credits and A/B/C screens match the [NES-L8-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/loopz.shtml). US NES likely, exact revision unknown. Region identification is provisional. The manual describes Select for players/options, Down for game type/tune, Start to proceed/pause, A rotation, B placement, directional movement, A+B+Select reset. A uses a level cursor and simultaneous two-player play. B starts from a high-score prompt and rewards score targets with loop reconstruction. C starts with a password then shows the complete loop before taking pieces away. The manual describes passwords every five screens and extra lives every ten. The [mixed-platform GameFAQs list](https://gamefaqs.gamespot.com/gameboy/585791-loopz/cheats) includes four-letter passwords, incompatible with this ROM's three-symbol UI. No use made of them.

Local tests in scenarios.json confirm the menu route, separate player level selectors, pause disguise, Game B high-score prompt, Game C default screen 01, puzzle setup and the bonus and congratulations displays (latter two artificial). The fixed code $FF0D checks ten triples at $FF55, with $E73A selecting indices 0,5,…45. $ED38 and $F017 check zero-based 49. The congratulations path also checks for nonzero score before the game-over sequence. A hardware or natural playthrough is unverified.

Round 1 redirect confirmed the separate idle credits by shortening the menu timeout and divider to 1 at the options screen. Start returns to options. This is an artificial visit. See [scenario](scenarios.json) and [frame](redirect/r001-contracts/redirect1-credits.png).

## Release identification for the public description

The [NES release list](https://www.digitpress.com/lists/nintendo_oldgames.pdf#page=50) and [North American release listing](https://ttabvue.uspto.gov/ttabvue/ttabvue-92075393-CAN-107.pdf#page=261) agree on Mindscape’s 1990 release. The [US catalog entry](https://vgmpf.com/Wiki/index.php?title=Loopz_%28NES%29) and [manual](https://www.world-of-nintendo.com/manuals/nes/loopz.shtml) support the title Loopz and the timed puzzle mechanic. This identifies the published game without asserting an exact cartridge revision.
