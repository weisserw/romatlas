# Gameplay research

The initial research record follows below.

## D1 — Swords and Serpents

English NES title confirmed at frame 150, Interplay and Acclaim credits, exact revision unknown. The [US manual](https://mikesrpgcenter.com/manuals/nes/Swords_and_Serpents.pdf) describes 16 floors of 16 × 16 cells, combat/run choices and maps omitted from saves. [AverieZen's walkthrough](https://gamefaqs.gamespot.com/nes/587676-swords-and-serpents/faqs/21153) suggests the stairs to floor 8 converge, deepest floors contain powerful enemies and a dragon ends the quest. These were experiment hints, not map evidence. See [tested scenarios](scenarios.json).

Start advances title and credits, A accepts one controller, new game and the existing party. Up steps forward, left/right turn, A caused enemy HP loss in combat. Single-player confirmed, 2/4 player options visible. $35 is zero-based floor, $2E/$2F XY, $32 facing, $33/$34 cell base. Bank 5 lists keyed by XY make targeted arrival events practical at frame 616. Stairs 7 to 8 and dragon tile 16 (8,8) tested by editing before arrival. Dragon HP at $0684 zero triggers victory check, password screens and Hall of Fame. This bypasses combat and leaves earlier floor graphics/state partially initialized. Floor picker at 6:$B6B8 uses $8B and $B755 coordinates. $CA19 checks a 19-mask sequence before opening it, untested. No natural late-game claim.

## Release identification

The payload CRC32 3417EC46 matches the [US cartridge listing](https://gamehacking.org/game/31060). [GameFAQs](https://gamefaqs.gamespot.com/nes/587676-swords-and-serpents/data) lists the 1990 US release. [MobyGames](https://www.mobygames.com/game/16853/swords-and-serpents/) and [Co-Optimus](https://www.co-optimus.com/game/3594/classics-nes/swords-and-serpents.html) corroborate the dungeon RPG and shared party description. Multiplayer was not tested.
