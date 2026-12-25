# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

Ninja Crusaders, NES, American Sammy 1990 title and NA trailer. Exact revision not identified. Consulted [manual](https://www.digitpress.com/library/manuals/nes/Ninja%20Crusaders.pdf) and [SaltCod guide](https://gamefaqs.gamespot.com/nes/587487-ninja-crusaders/faqs/38153) for player selection, continue and later stages. They suggest two-player selection, continuing after losing lives, weapons, swimming and boss encounters. No external source establishes mapped bytes.

Local Start enters one-player mode. Select then Start gave both player sprites and scores. Right with A/B moved the ninja, and holding B changed $0302 from 0 to 1, consistent with a form change. The long hold route ended in a grey transition. No claim about swimming or all weapons. Start after forced GAME OVER returned to the 1-1 card. Use emulator.input with the whole buttons array and [] on release. See [scenarios](scenarios.json) for 3-1, 5-2, boss and ending shortcuts via $FA, $A7/$A8, $0304 and $53. No password needed.

The 131072-byte PRG has CRC32 3D1C4894, matching the [US listing](https://nesdir.github.io/3D1C4894_USA.html). The [release catalog](https://www.nesworld.com/nes/files/rarity/nes_games.pdf) corroborates the 1990 US date. The manual links throwing stars to the tiger transformation.

R1 [paired test](redirect/r1-fixed/paired.log) confirms the extra actor after setting a transformed player during phase two. [Second ending page](redirect/r1-fixed/probe.log) waits for input, Start returns to stage index zero. CompletedRuns >= 2 skips this ending call.
