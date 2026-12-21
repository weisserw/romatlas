# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Kiwi Kraze (USA, 1991)

[Title](../traces/boot.png) identifies Taito of America and Software Creations. PRG+CHR CRC32 563C2CC0 matches [US code listing](https://gamehacking.org/game/30052). Exact board revision beyond workspace metadata unknown. Listing suggests $04 (called fake level), $8F boss hit points and $04C4 hit immunity. Local loader and HP results support $04 for player 1 before initialization, $8F in boss mode and a countdown pair $04C3/4 for temporary protection. No permanent cheat assumed.

[NEStalgia NES discussion](https://nestalgiacast.com/episodes/454-kiwi-kraze-a-bird-brained-adventure/) suggests Select alternates players, 20 levels, world four ship section and final ice area. Local title offers Select and Start, one player tested. World four has a duplicated displayed stage index ($F522 converts 15 and 16 to 15), so internal values extend to 20. Boss trigger normalizes >=16 by subtracting one. $A184 and $A18E in PRG13 give target scroll origins. Ordinary progression includes climbing, shooting, flight, water and cage rescue. Tried movement plus A+B, Start pause map, world loaders, boss arenas and artificial rescue, see [routes](scenarios.json). Water navigation, second player and independent button isolation unverified. No password needed. No external fact used alone to mark bytes.

### Release identification for the public description

[The US cartridge record](https://nescartdb.com/profile/view/534/kiwi-kraze-a-bird-brained-adventure) lists Kiwi Kraze: A Bird-Brained Adventure! as NES-2K-USA, released in 1991. The PRG, CHR and combined CRC32 values match this image after excluding its 16-byte header (349391B5, AEEF4E62, 563C2CC0). [Arcade History](https://www.arcade-history.com/game/55274/kiwi-kraze-model-nes-2k-usa) corroborates the release. The [NES manual transcription](https://www.world-of-nintendo.com/manuals/nes/kiwi_kraze.shtml) describes stealing balloons to fly. This gameplay description is independent of the edited stage visits.
