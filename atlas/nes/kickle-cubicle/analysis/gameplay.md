# Gameplay research

External descriptions guide experiments. The scenario log distinguishes observed results from untested routes.

## Round 1 · Kickle Cubicle

The English NES title ties the local cartridge to Irem America, 1990. Likely North American, exact revision unconfirmed. See [title capture](p1/select.png). The [NES manual, page 5](https://www.retrogames.cz/manualy/NES/Kickle-Cubicle_-_NES_-_Manual.pdf#page=5) lists d-pad movement, A to create/remove pillars, B to freeze and push, Select to switch to Password or sacrifice a life, Start to start/pause. Tested movement and action inputs in Garden Land, Fruit Land and Special Game. The diary opens after Select then Start. Individual collision outcomes and full password entry remain unverified.

[GameFAQs](https://gamefaqs.gamespot.com/nes/563431-kickle-cubicle/cheats/) and [Neoseeker](https://www.neoseeker.com/kickle-cubicle/cheats/nes/) suggest controller 1 Down at reset then Select for Special Game or controller 2 Up for first boss. Controller 2 A+B on startup did not establish sound test by frame 89. Listed passwords LYSe bFBa (Wizard King) and FbgJ IYAX (Special) untested. Instead, direct local evidence supports bank 6 dispatcher shortcuts in [scenarios](scenarios.json), including Wizard King, its aftermath and Special Game. These are artificial visits. The routes do not prove natural progression or password validity.

Release cross-check for public metadata — [MobyGames](https://www.mobygames.com/game/26089/kickle-cubicle/releases/) lists the US NES release in September 1990, consistent with [Nintendo Life](https://www.nintendolife.com/games/nes/kickle_cubicle). [VideoGameGeek](https://videogamegeek.com/videogame/76820/kickle-cubicle) describes building bridges with frozen enemies.

Redirect 1 continued the post-battle dialogue with intermittent A presses through [Princess Mira](redirect/r01-tails/cine1.png) and the [ceremony](redirect/r01-tails/cine2.png). See [replay](redirect/r01-tails/ending.py) and [scenarios](scenarios.json). Artificial boss state, no further RAM edits. PollPromptButtons in bank 7 accepts either face button. The subsequent invitation to Special is visible in source at lines 25345–25380. Its appearance in this run and full credits remain unverified.
