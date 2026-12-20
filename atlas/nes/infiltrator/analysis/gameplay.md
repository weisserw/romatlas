# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Infiltrator, English NES, Mindscape 1989

Title and copyright in [menu0](d1/menu0.png) and [probe0](d1/probe0.png). Likely North American release, revision unverified. [NES manual](https://www.digitpress.com/library/manuals/nes/Infiltrator.pdf#page=3) describes Select to move the initial arrow, other face buttons to confirm, D-pad for passwords and three flight/infiltration pairs. Confirmed Start, Select, direct ground start and password interface (scenarios.json), plus ground Select inventory, D-pad movement and cockpit Start with rising instrument values. In-ROM briefings point to gas neutralization, prisoner rescue and missile site destruction. $FF45 holds NERV, HOOT, GUMP, BOMB in the four-letter password comparison and landing display domain, not tested for acceptance. Use $AB=1,3,5 and $AC=4 in menu for bases, $F650 task for flight and $8238 for landing after flight initialization. See clean then ending for actual terminal sequence. No separate boss or bonus route established.

The 1989 date above refers to the in-game copyright. The published US NES title is Infiltrator. The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=6) and [US cartridge listing](https://www.arcade-history.com/game/55228/infiltrator-model-nes-if-usa) support 1990 as the US release year for the README.

## Round 1 redirect

Menu parity and the six navigation pointers distinguish outbound 0, 2, 4 (20.3, 82.7, 27.4) from return 1, 3, 5 (50.9). Start launches. Manual control follows gauge 2340. Select steps the action backward, Start forward, B executes. [Assisted checks](redirect/r1/review.md) reached mission 2 radio and map, and mission 4 contact and gunfire. See [recipes](scenarios.json). No ordinary victory claim.
