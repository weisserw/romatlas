# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 | Thunderbirds

English NES release, likely US based on English title and license material. Exact revision unconfirmed. No region metadata assumed beyond iNES and NTSC debugger defaults. The [manual](https://www.digitpress.com/library/manuals/nes/Thunderbirds.pdf) suggests Up/Down for Continue, Start to select or pause, A/B with left/right for password entry. The [guide](https://manuals.plus/m/9edf27fd03002a4ad3980f24be832be712a2c6c211ab2dae99bd36dc9d1e54ac) suggests vertical speed control and B for orbital configuration. [Cheats](https://www.consoledatabase.com/cheats/nes/thunderbirds/) suggest paused Up+Left+A+B+Select then resume to complete a level and 88 60 72 for the final mission. This password and precise weapon/orbital effects remain unverified.

[Routes](scenarios.json) confirm the title, transmission, map, launch, flight, Continue screen and skip combination. Start skips long opening scenes. The cheat matches $D44F testing $7E against EA while paused, then setting bit 7 of $87. Stage setup loads PRG maps from pages 1 or 2 and mission stream data in page 6. Scenes $1A through $26 include twelve mission records (a duplicate entry seam at $23/$24). The final mission uses selector $24 and command 05 09. Stage RAM edits and an exit-bit shortcut led through the villain dialogue and [staff roll](r1/ending8.png). This does not establish a natural final victory or an ordinary boss kill. No separate bonus mode established.

### US identification and release check

The [NES Directory US record](https://nesdir.github.io/2DDC2DC3_USA.html) identifies Thunderbirds, NES-T5-USA, September 1990. SHA-1 over input after the 16-byte header matches 512dac9d8cb201c64176325fc7bd685de14c4bd8. Separate 128 KiB PRG and CHR CRC32 values also match A2DA133B and 757D3DF5. [US cartridge listing](https://vgcollect.com/item/5608) corroborates the year. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/587701-thunderbirds/faqs/51731) describes a 60-day campaign and three-day repair penalty. These are gameplay references for the public description, independent of classification.

## Round 1 redirect

[Replay](redirect/r1-check/review.md) confirmed Continue controls after waiting until frame 394. A increments the active byte, Right changes fields and B decrements. The reference 88 60 72 values written directly into the three fields led to mission 09. Full controller entry untested. At that mission an empty meter and one remaining day led to the [Game Over screen](redirect/r1-check/terminal3.png). The first mission controller skip changes the available marker from index 0 to 1 while leaving two other choices available.
