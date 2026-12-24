# Gameplay research

## Identity
- Published English title: **Little Nemo: The Dream Master**
- Genre: platform game (side-scrolling action platformer)
- US NES release year: **1990**. Checked again on 2026-12-23. Wikipedia gives September 1990. Search summaries for other sites give August 31 or September 4, 1990, so the exact day is not settled.
- Developer/publisher: Capcom (title screen: Capcom U.S.A. 1990, TMS 1989)
- Sources: https://en.wikipedia.org/wiki/Little_Nemo:_The_Dream_Master (title, "Platform game", US September 1990, citing Nintendo of America's NES list and EGM, November 1990).
  https://www.hardcoregaming101.net/little-nemo-dream-master/ (1990; "typical NES side-scrolling platformer").
  Search-result summary only, page itself returned 403: https://www.giantbomb.com/little-nemo-the-dream-master/3030-15110/releases/ (1990-09-04).
- Local confirmation: title screen text; internal header $FFF0-$FFF9 maker byte $08 with valid PRG/CHR checksums.

## Sourced facts and confirmation
| Finding | Source | Status in this ROM |
|---|---|---|
| Dream Select: at title press Up, Select, Left, Right, A, A, B; each A skips one level; Start | https://almarsguides.com/retro/walkthroughs/nes/games/littlenemothedreammaster/ | Confirmed by input; code table $CAD7, limit stage 7 at e:ca4d |
| $8C keys, $8D lives, $97 level 0-9, $0490 form 0-8, $04D0 x, $0500 y, $05D0 life | https://datacrystal.tcrf.net/wiki/Little_Nemo:_The_Dream_Master/RAM_map | Confirmed except $8D: here $8E is lives and $8D is locks remaining |
| Forms: Nemo, Frog, Lizard, Mole, Crab, Fish, Gorilla, Mouse, Bee | same | Order used by 9-entry form tables at $ED78-$EDB6 |
| Keys open a set number of locks at each exit | Wikipedia | Confirmed, stage 0-6 lock counts $EE5F = 6,6,6,5,7,6,7 |

tcrf.net's page for this game returned text addressed to AI agents instead of game facts. It was ignored and is not used as a source. strategywiki.org, giantbomb.com and nintendolife.com returned 403.

## Controls (observed)
D-pad move/climb/crouch, A jump, B candy (weapon from Nightmare Land on), Select leaves an animal
(toggles weapon/candy in stages 7-9), Start pauses.

## Stages ($97)
0 Mushroom Forest, 1 Flower Garden, 2 House of Toys (auto-scroll), 3 Night Sea, 4 Nemo's House,
5 Cloud Ruins, 6 Topsy-Turvy, 7-9 Nightmare Land parts 1-3 (each ends in a boss: object types $3E/$3F, $42, $44).

## Useful RAM contracts
$98 area in stage, $99 global area, $55/$56 camera x, $58/$59 camera y, $69-$6C camera room bounds,
$04C0/$04D0 player x, $04F0/$0500 player y, $0630 invulnerability timer, $8F weapon selected,
$95 boss-defeated flag, $05E0,x object flags (bit7 boss, bit1 shielded), $05D0,x object life.
Warp: set $69-$6C, $98/$99, player and camera words together (tools/progress.py warp()).
