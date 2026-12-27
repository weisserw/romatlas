# Gameplay research

The [US release record](https://gamefaqs.gamespot.com/nes/587160-rainbow-islands/data) lists Rainbow Islands, NES-RL, June 1991. The [US manual](https://www.world-of-nintendo.com/manuals/nes/rainbow_islands.shtml) uses this short title and describes climbing and breaking rainbows. The title screen adds a subtitle.

## Round 1, US NES

Local title reads Rainbow Islands, The Story of Bubble Bobble 2, Taito 1991 and Nintendo of America. PRG CRC32 9EA1DC76 matches the [US listing](https://gamehacking.org/game/30653). That source suggests boss HP $38, big diamonds $598 and selector history $5AC..$5B4. Confirmed the zero HP effect twice at the final encounter and the bit display for $598=7F. $CE9F compares the stored mask against 7F. Setting the world directly bypassed this gate.

[GameFAQs](https://gamefaqs.gamespot.com/nes/587160-rainbow-islands/cheats/) gives the title sequence. Wait for PRESS START, tap Left B Right Up Down Left Right B A. Local test at frame 620 showed World 2 after A. Six more A taps wrapped to 1. Start launches play. Use A to jump, B to shoot rainbows and Start to pause. $F470 tests an A edge while waiting for a dialogue response and $AC65 tests Select during the ending choice.

[StrategyWiki Taito guide](https://strategywiki.org/wiki/Rainbow_Islands/Taito_NES/SMS_Guide) suggests four rounds per island, bosses, a reward choice and a secret eighth island with seven large diamonds. The time table $D267 and tested World 8×4 display agree with this organization. Stage select cycles only the first seven. Do not transfer Master System behavior. See [scenarios](scenarios.json) for the debugger route from world one to the final boss, ghost, treasure dialogue, rescue, beach, staff roll and return. The shortcut does not demonstrate a full unmodified playthrough.
