# Gameplay research

Game identified locally from title screen and PRG text: **Dragon Spirit: The New Legend**
(Namco/Bandai, NES, NTSC/US, MMC3). Credits strings "GAME DESIGN HARO 7000" etc. in PRG bank 1.

## Sourced (unconfirmed unless noted)
Search results summary (2026-12-06), sources: https://strategywiki.org/wiki/Dragon_Spirit:_The_New_Legend ,
https://tcrf.net/Dragon_Spirit:_The_New_Legend , https://www.hardcoregaming101.net/dragon-spirit/ ,
https://almarsguides.com/retro/walkthroughs/nes/games/dragonspiritthenewlegend/
- NES adds a new initial (prologue) stage vs. Zawel. Clearing it in one life -> Blue Dragon (normal) mode,
  nine stages. Failing -> Gold Dragon (easy) mode, roughly half the stages, different ending.
- Hidden sound test: on Sound Test screen press B,Up,Up,B,Down,Down,B on controller 2; Left/Right changes level
  (single source; unverified).
- Stage 7/8 may be castle-interior stages (sources disagree).

## Locally confirmed (this ROM)
- Controls via toolkit: `emulator.input` takes `{"buttons":[...],"port":1}` (full held set; not button/pressed).
- Boot: title appears ~frame 175; pressing Start from title starts a story prologue ("The hero AMRU disguised
  as a BLUE DRAGON ... MONSTER ZAWEL"); repeated Start presses advance to prologue-stage gameplay ~frame 1475.
- Joypad RAM: $E0/$E1 raw serial bits, $2A(,x) held, $28(,x) newly pressed (read routine $DA9A bank 14).
- Attract (no input): title fades, then story text ("Time went by. The abominable incident by ZAWEL...").
- Failing the prologue stage led to the Galda story, then a transformation cutscene and "AREA 1 THE PALEOZOIC ERA REST 2"
  with a gold dragon (Gold Dragon mode), consistent with sources.
- Area names in PRG (bank 1): Paleozoic Era, Volcano, Jungle, Grave Yard, Cave Road, Glacier Land, Deep Sea, Dark Quarters, Dark Castle.
- RAM shortcuts (artificial): from the pre-card cutscene snapshot write $47=n, $55=n (0..8) to start area n+1; $54=1 gives the blue dragon.
  $51 = lives. $81:$80 scroll position (patching it corrupts the map). $36 main state (writes get overwritten).
- Game over screen: tombstone "GAME OVER" + "Defeated" text (S06).
