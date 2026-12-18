# Gameplay research

The routes below distinguish published instructions from local observations. See [scenario records](scenarios.json) for inputs and assisted tests.

## Round 1 – Heavy Barrel, NES

[US cart record](https://nescartdb.com/profile/view/513/heavy-barrel) matches the combined PRG+CHR CRC32 34EAB034. The title shows Data East USA and 1988/1990. [Console Database](https://www.consoledatabase.com/cheats/nes/heavybarrel/) suggests seven stages and a title shortcut using second-pad A plus direction. Treat that shortcut as version-dependent and unverified. The US title reader at bank 2 $A626 clocks $4016 and selects one or two players with Select, then Start. The tested alternate route uses RAM and the actual stage loader, described in [scenarios](scenarios.json).

Start after the title settles, press A or B to skip the airborne briefing, then move and press A/B. A player descends to the beach, with ammo and lives in the HUD. The main loop changes banks to update player, scroll, objects and graphics. Stage 3 has a ladder, 6 a green platform and 7 a mechanical interior. The stage 7 encounter checks screen 8 before allocating multiple linked objects. A separate exit bit enters the congratulations and staff scroll. No ordinary route to the end or two-player test is claimed.

### Public description checks

The [US cartridge catalog](https://nescartdb.com/profile/view/513/heavy-barrel) gives March 1990 and two players. The [NES instruction booklet](https://www.retrogames.cz/manualy/NES/Heavy_Barrel_-_NES_-_Manual.pdf) describes finding keys to six lockers containing the pieces of the Heavy Barrel. These are published game details. The recorded runs do not establish collection of all six pieces.

### Redirect 1 stage 2

[Artificial stage 2](redirect/r1-motion/stage2.png) shows pipes, mechanical scenery and the play HUD. Advancing the spawn cursor to the paired group [introduces two moving objects](redirect/r1-motion/spawn.png) at the edges. [Scenario and replay](scenarios.json) record this test. It supersedes the earlier deferral for stage 2 only. No natural progression claim.
