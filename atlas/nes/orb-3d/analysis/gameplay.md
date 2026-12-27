# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Orb-3D
The title and Hi Tech Expressions logo, copyright 1989/1990, English story and 30 stages match the USA manual at https://www.world-of-nintendo.com/manuals/nes/orb-3d.shtml and https://www.nesfiles.com/NES/Orb3D/Orb3D.pdf . Exact revision unverified. Guide hypotheses from those controls and https://www.youtube.com/watch?v=2k-mMOS4IBo include vertical shield steering with up/down, A depth control, B refueling and Start pause. Local tests with Start on three successive screens reached play. Paddle movement and action confirmed in traces/ball.ppm and traces/dock2.ppm, B did not give a sustained verified station screen. Level 16 has magnets, level 30 cards. Defeating Krohn leads to the congratulations and scrolling credits routine. Artificial completion documented in scenarios.json. Local $8318 comparison at menu bank 4 against $88C6 suggests A B Left B A Right before Start changes $24..28 via carry, untested. No stage password required for debugger route.

## Round 1 redirect
[Additional edited routes](scenarios.json) confirm ORBIT in chamber 19, Vern's Orb-O-Rama refueling map, purple bonus on visit four and the fuel exhaustion menu. [Setup trace](../traces/window19.json) follows the word setup return, separate from the unconfirmed clear-loop byte. [Review](redirect/r1/review.md).

## Public title and release check

The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=9) lists Orb-3D under Hi-Tech in October 1990. The [US cartridge record](https://nescartdb.com/profile/view/2554/orb-3-d) agrees on the date. The [NES-5H-USA instruction book](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Orb-3D-Game-Manual.pdf) confirms the title punctuation, vertical force shields, dive control and direction-dependent targets. These support the game description independently of the copyright screen. See [redirect findings](redirect/r1/review.md) and [routes](scenarios.json) for the later station and bonus tests.
