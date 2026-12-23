# Gameplay research

## Identity
- Title screen (local, natural boot; evidence/frames/title.png): **Lethal Weapon** (NES).
- ROM-internal signature at CPU $C000 (bank 7): "version 0.8 5/12/92 eurocom developments ltd."
- US NES release: **April 1993**. Two sources agree, both read as search-result text only, not as fetched pages:
  Giant Bomb's release list and The Cutting Room Floor. VideoGameGeek shows 1992 with no month or day; Wikipedia says
  "1992 and 1993" across versions.
- Developer Eurocom, published by Ocean (Wikipedia; Eurocom confirmed by the ROM signature).
- Genre: side-scrolling beat-'em-up, single player.

Sources
- https://en.wikipedia.org/wiki/Lethal_Weapon_(video_game) (fetched)
- https://www.hardcoregaming101.net/lethal-weapon-nes-gb/ (fetched)
- https://almarsguides.com/retro/walkthroughs/nes/games/lethalweapon/misc/controls/ (fetched)
- https://giantbomb.com/lethal-weapon/3030-2896/releases/ (search-result text only)
- https://www.mobygames.com/game/nes/lethal-weapon_ (search-result text only)
- tcrf.net's page returned text directed at AI agents instead of game content; not used as a source.

## Distinctive feature
Two partners share the game: walking to the left screen edge swaps Riggs and Murtaugh. Each keeps separate
health ($41/$42) and ammunition ($3F/$40), and the resting partner is held off screen (source: HG101;
mechanics confirmed in code at $D3AA SwapCharacter). HG101 says the incoming partner has full health; in this
ROM $D3AA loads the partner's own stored health, so that wording is not exact: $C996-$C9B2 instead gives the
resting partner +1 health (if alive) and +1 ammo every 32 frames, up to $20 each.

## Controls (Almar's Guides; button effects partly confirmed locally, see scenarios.json)
D-pad: walk in depth and sideways. A: jump. B: punch (Murtaugh) / kick (Riggs) / fire or use the held item.
B in the air: flying kick. Select: gun or hand-to-hand. Start: pause, and advance screens.

## Items (code: pickup type $056C, dispatch $D7FA)
Type 5 only for character 0 and type 6 only for character 1 ($D825-$D834). HG101 describes Riggs picking up
knives and Murtaugh crates, which fits; types 4-6 set carried-weapon mode $3D=2-4. Type 7 +$10 ammo, type 8
+$10 health (cap $3F), type 9 sets $05ED+character=$30, a countdown during which enemy projectiles
(type 3) are blocked at $F5FA-$F60E.

## Stages (ROM text strings, $A05F table; 3 levels x 3 stages)
1-1 the park, 1-2 the camp, 1-3 the exhibition; 2-1 the mall, 2-2 the gardens, 2-3 the docks;
3-1 downtown, 3-2 the suburbs, 3-3 the freeway. A map screen precedes each stage.
Enemies come in waves tied to camera position; boss-type enemies carry their own hit points (HG101: a fat man,
a shirtless kung-fu fighter, a man in a suit, and a helicopter). HG101 mentions a bomb-defusing car-park stage.

## Ending
After 3-3 the game shows an "LA NEWS" front page ("Crime rate drops! Hero cops clean up streets"), Start leads
to staff credits, then the title (local, artificial state: scenarios.json E1). Losing both partners shows two
police personnel records stamped CLOSED, then CONTINUE / END (G1). No password system was seen.
