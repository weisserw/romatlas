# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Genghis Khan, English NES

The padded GENGHIS-NES10 identifier, English title, Koei copyright and US licensing identify the target. The exact revision relative to guides is unverified. [NES manual scan](https://www.digitpress.com/library/manuals/nes/Genghis%20Khan.pdf) and [manual index](https://frameadvance.net/sources/koei-genghis-khan-nes-manual/) suggest single-player Mongol unification, then World Conquest with up to four rulers. [Manual transcription](https://manuals.plus/m/28e7d549bc2b3662da3055998908878ece8b3edece3fa257e823f1a554931050) suggests war against neighboring states and command-unit victory. No passwords required to enter the later scenario. Dates from guides are unreliable here. Local World Conquest showed winter 1205, spring 1206.

Confirmed locally via [scenarios.json](scenarios.json). Start opens scenario selection at the title. Down and A select World Conquest. A accepts single player, level and ruler choices. Use B to end prince review, A to confirm settings. Inputs are port 1 arrays with explicit release. Seasons advance through orders and country rotations. The title song plays through the NMI switch to PRG 28/29, the title graphics use 26/27, and World Conquest runs in multiple modules including 2/3. $006E records the first controller. Bank 0 $A622 requests service 6 and compares its result to 8 for Start.

The world-victory text and the horseback sequence were displayed by artificial VM routing. These tests skip country ownership and do not establish natural victory, an actual scenario conversion, or intact post-ending state. See [investigation.md](investigation.md). No stage boss is expected for this strategy game.

## Release identification and later checks

The PRG payload after the 16-byte header has CRC32 2225C20F. This matches the USA cartridge entry for [Genghis Khan in NesCartDB](https://nescartdb.com/profile/view/919/genghis-khan). Its January 1990 release agrees with the [GameFAQs US NES listing](https://gamefaqs.gamespot.com/nes/587298-genghis-khan/data) and [NES game list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf). The campaign transition described in the manual is a feature of the released game. The local tests reached the two scenarios separately. See the [redirect report](redirect/r1-review/review.md) for natural surrender, artificial combat and final display checks.
