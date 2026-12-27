# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Phantom Fighter

English NES release, likely US per license and title [capture](d1/t2.png), revision uncertain. [Manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Phantom-Fighter-Game-Manual.pdf#page=8) suggests D-pad and A for password entry after a game over or village. [Gameplay account](https://americanluchalibre.com/phantom-fighter-nes/) describes eight villages, three jades for a boss cave, houses, jumping and melee. Tested Start for title / new game, Down then Start for Continue, A and Right in password UI. Speed choices on title options. Right and Left move along the street, Up enters doors. Alternating A and release advances dialogue. A/B tested during encounters without isolating individual attack effects. See [scenarios](scenarios.json) for inputs, loss and password evidence and shortcuts. Internal door search at $D70B selects 10-byte records by town and proximity. $D66B gates type 3 entry on $87 >= 3 when $7B is nonzero. $69 signals town completion, wrapping $4B from 7 to 0 selects ending. Later tests artificial, no sourced password required.

The whole PRG CRC32 CC37094C matches [NesCartDB's US NES-KY-USA entry](https://nescartdb.com/profile/view/386/phantom-fighter), dated April 1990. The [MobyGames overview](https://www.mobygames.com/game/25949/phantom-fighter/) describes exchanging ancient scrolls for martial arts training, a feature used in the public description. This is external gameplay context.

Redirect 1 [terminal shortcut](redirect/r1-closure/notes.md) extends Ending to the first staff caption and skips remaining caption groups to the FCI logo loop. This artificial route leaves some prior letters visible.
