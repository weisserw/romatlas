# Times of Lore (NES, US)

Local title, PRG CRC32 0F86FEB4 and [cartridge identification](https://nescartdb.com/profile/view/1229/times-of-lore) point to NES-5T-USA. Revision unspecified. Tested under the NTSC debugger only.

[Legacy of Games, NES walkthrough](https://legacyofgames.com/2026/01/11/walkthrough-times-of-lore-nes/) suggested the Blasted Spot switch dungeon, chime, abbey, prisoner and Sphere quest. The guide predicts that using the Sphere near the seated Abbot leaves a medallion. Confirmed the latter experimentally with area and inventory edits, see [routes](scenarios.json). The earlier quest dependencies, scroll travel and Lyche fight remain untested. No external description classified a byte.

Start on the title, use directions and A at hero selection, A to pass the biography. Walk with the pad, hold A to swing, press B for the icon menu. The use icon is four steps right from the first and pickup three. A confirms selections and advances ending pages after fades. Return to Times of Lore offers a separate resume path, untested here. Reuse inn.bin locally with the configured build. Interior ID 5, Sphere item 10, actor 54 and medallion 8 are practical late-game anchors from this ROM. See investigation.md.

## Release identification

The US program CRC32 (header excluded) matches [NesCartDB](https://nescartdb.com/profile/view/1229/times-of-lore). Its May 1991 date agrees with the [MAME software listing](https://arcade.vastheman.com/minimaws/softwarelist/nes/timelore). The [NES game description](https://www.gamesdatabase.org/game/nintendo-nes/times-of-lore) supports the three hero choices and real-time action RPG description. The local route tested the Knight only.
