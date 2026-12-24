# Gameplay research

Routes and supporting captures are listed in [scenarios](scenarios.json). External guidance and local observations are distinguished below.

## Millipede, NES, round 1

Local title credits identify HAL America, 1988, licensed for Nintendo of America. Likely North American edition. No revision assertion. [NES gameplay account](https://takeontheneslibrary.com/finished/156-millipede/) suggests Select cycles options, Game B raises difficulty and waves repeat after sixteen. Tested via [scenarios](scenarios.json) with port 1. Start opens menu and Start again begins play. One Select before second Start sets mode 1 and starts difficulty at ten instead of zero. A with directions moves and fires. HUD score and projectile movement visible. The menu supports four positions, with two-player paths inferred at C981 and CED5. Wave indexing wraps at sixteen (CEF6) even though difficulty can increase. The patched internal pattern is separate from the HUD round digits. Game Over reached. No independent final boss, credits or password route identified.

The cartridge payload CRC32 AE52DECE matches the [US NES Directory entry](https://nesdir.github.io/AE52DECE_USA.html). [MobyGames](https://www.mobygames.com/game/9112/millipede/releases/nes/) also lists the 1988 US NES release. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Millipede-Game-Manual.pdf#page=4) describes timing arrow shots at DDT bombs to hit a nearby millipede. This description supports the public game summary separately from execution evidence.
