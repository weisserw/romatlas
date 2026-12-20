# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1
Title and credits in traces/dest.ppm and traces/title.ppm identify Indiana Jones and the Last Crusade, NES Taito America 1990, English. Likely North America, exact revision unknown. Manual at https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Indiana-Jones-and-the-Last-Crusade-Game-Manual.pdf page 3 suggests Select skips movie or confirms highlighted destination, A/B advances, up/down changes choice. Test via scenarios.json. Local dispatch at physical 3d950 uses A as system selector. See stages.py for artificial tests. No version equivalence assumed.

The [manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Indiana-Jones-and-the-Last-Crusade-Game-Manual.pdf) pp. 13–22 describes Venice carving reconstruction, Castle Brunwald rescue, tank combat, motorcycle jump with A, and temple maze, leap and Grail selection. Ship availability depends on difficulty. A/B on a highlighted cup should confirm a choice. No password tested. The opening Select/A sequence reached the ship with normal inputs. Stage images st1–5 and st7–9 match distinct systems or story screens via artificial dispatch. st6 did not show a playable maze. The temple sequence and natural ending route remain unresolved. See scenarios.json and coverage1.txt. Version and difficulty differences can affect routes.

### Redirect r1-contracts

Source lines 30269 and 31145 expose the temple grid via $17 bit 0 and the timer $69/6A. Artificial grid and timeout routes in scenarios.json. The clue appears and the timeout advances to the dark trial, but a successful leap is unconfirmed. The Grail choice, sunset and continuation already have separate representative visits. No evidence of a further distinct boss or credits gate requiring a shortcut. The remaining structural questions concern skipped timing prefixes and isolated stubs, with little prospect from repeating these controls.

## Release identification and later tests

The 1990 credit is distinct from the US release year. [Nintendo Life](https://www.nintendolife.com/games/nes/indiana_jones_and_the_last_crusade) lists Taito and the North American NES release in March 1991. [MobyGames](https://www.mobygames.com/game/21730/indiana-jones-and-the-last-crusade/) corroborates the title, publisher, year, action genre, motorcycle section and Venice puzzle. These match the distinct systems seen here. Exact revision remains uncertain. In later [scenarios](scenarios.json) the temple clue grid appeared after a quest flag edit. Timeout advanced to darkness. A successful leap, a separate credits roll and natural completion remain unconfirmed.
