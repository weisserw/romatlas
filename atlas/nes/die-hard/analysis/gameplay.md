# Gameplay research

Game identified locally from the copyright screen: "Die Hard" (NES), (c)1991 Activision / Pack-In-Video, licensed by Nintendo (MMC1, 128K PRG, 128K CHR). No online sources consulted in round 1 (not needed for the easy gains taken).

Locally confirmed (round 1):
- Attract loop: copyright -> story cutscenes -> gameplay demo -> Activision logo -> title -> story.
- Story cutscene text advances with Start; after the cutscenes, gameplay starts (top-down Nakatomi floor view; red bar = likely foot/health meter).
- D-pad moves McClane, A fires; Select/Start change palette (pause/menu-like); untested meaning.
- Random play dies within ~1500 frames -> game over -> attract.

RAM observations: $0490 = PRG bank of level data (0 observed), $0497 = level/area index (bank5 table $AB9B), $049A = main state index (jump table $C05D), $62 = current PRG bank, $73 = frame counter.
Unresolved: health, floor, terrorist count RAM; upper floors/ending (lead L1-006).

Commentary round 1 (static, tentative): player health $AC (16), enemies-left counter $AB
(starts 40, story triggers at 19/16/3/1), game clock $AE-$B0 (starts 4:00), story stage $AD,
pickups set PickupFlags $0779, Start during play shows status screen $17. Not runtime-verified (L1-008).
