# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 – Nintendo World Championships 1990, NES
Confirmed title artwork and competition flow on volatile-RAM analogue (NES-01), NTSC model, exact revision unknown. [Strategies](https://www.speedrun.com/nwc/guides/2g7c1) suggests P2 Start, 50 Mario coins then racing and deterministic Tetris. Port 2 Start confirmed with complete buttons array. Right+B then A jumps over enemies in 1-1. Race course loads automatically, Up+B and A+B attempts still showed zero speed. Try longer after countdown. Tetris Down accelerates and A/B rotate, left/right steer. End via RAM IRQ handler displayed TIME and composite score (Mario x1, race x10, Tetris x25). Coin target, racing threshold, sequence determinism and elapsed timer not tested. See scenarios.json for shortcuts. No guide used as classification evidence.

R1 analogue only. Hold A without B to accelerate, B takes priority in RaceUpdateSpeed. [Race](redirect/r1/race.png) shows 83 km/h. Cursor shortcut to finish led to Tetris. Injected credit at 49 led to racing. Setting world 7 before mode 1 reached [8-1](redirect/r1/jump.png). See scenarios.json for artificial routes and [research](redirect/r1/handoff.md).

## Release and route confirmation

[NesCartDB](https://nescartdb.com/profile/view/4627/nintendo-world-championships-1990) catalogs the U.S. competition title Nintendo World Championships 1990. [Heritage Auctions](https://comics.ha.com/itm/video-games/nintendo/nintendo-world-championships-1990-grey-wata-65-cart-0181-nes-nintendo-1990-usa/a/7263-28054.s) confirms the U.S. tournament distribution and year. [Nintendo Life](https://www.nintendolife.com/news/2009/06/retro_game_championship_contest_details) describes the 50-coin, race and Tetris sequence. No retail release or cartridge color inferred from the dump. The [round 1 redirect](redirect/r1/handoff.md) and [scenarios](scenarios.json) supersede early uncertainty about accelerating with A alone, the coin threshold and the race finish. The shortcut experiments tested those transitions on the diagnostic analogue. No continuous unassisted completion claimed.
