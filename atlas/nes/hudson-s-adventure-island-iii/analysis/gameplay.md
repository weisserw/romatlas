# Gameplay research

## Identification (confirmed locally, round 1)
- Title screen: "Hudson's Adventure Island III", "TM and (c) 1992 Hudson Soft, Licensed by Nintendo"
  (frame capture traces/scratch/boot.png). NTSC US release assumed (iNES, mapper 4 MMC3,
  128 KiB PRG + 128 KiB CHR, horizontal mirroring header bit). Bank 15 begins with ASCII tag
  "MAIN STEP" after a $FF $FF $0F "-PB" header; every PRG bank starts $FF $FF <bank#>.

## External sources (hypotheses until confirmed)
- Wikipedia: https://www.Wikipedia.org/wiki/Adventure_Island_3 — eight islands, each ending in a boss.
- almarsguides: https://almarsguides.com/retro/walkthroughs/nes/games/adventureisland3/ — lists a
  "level select" code Down, Up, Left, Right, B, A, B, A (entry point/screen not stated; UNTESTED).
- StrategyWiki TOC: https://strategywiki.org/wiki/Adventure_Island_3/Table_of_Contents (walkthrough text not fetched).
- No RAM map found online.

## Locally confirmed controls / flow (round 1)
- Power-on: ~240 frames palm-tree intro, Start -> title, Start -> island world map,
  A on the map -> ITEM SELECT screen ("NEXT AREA 1-1"), Start -> area 1-1 gameplay.
- In stage: Right walks, A jumps, B throws axe (standard Adventure Island controls).

## RAM shortcuts (artificial, confirmed to load distinct areas)
- $00D2 = area/level index into the 96-entry area-record table in PRG bank 11 ($A043 pointer list,
  19-byte records; loader 11:$A810 `lda $d2; asl; tax; lda $a043,x ...`).
- Recipe: at the ITEM SELECT screen (snapshot traces/scratch/snap/item1.snap) write $00D2=<index>,
  press Start (4 frames), wait ~116 frames: the selected area loads (e.g. $29 boss room (snake),
  $40 desert with dinosaur, $48 cloud area, $2F beach/sea scene, $20 cave, $08 cliff/water).
  These are artificial-state observations, not natural reachability.
- $D2=$58 is observed while the world map is displayed after the title.

## Round 1 findings (artificial, confirmed locally)
- Main mode $0070 / sub-state $0071 (15:$F0E8 dispatch, 13 entries). $70=2 during area play.
- Ending: from area gameplay write $70=3, $71=0 -> ending sequence (areas $2D crystal corridor,
  $2E sky/alien ship + pterodactyl, $2F beach credits "PRODUCED ... URACHAN"). Snapshot traces/scratch/snap/mode3.snap.
- 10:$A60E compares input history $0330-$0337 with Down,Up,Left,Right,B,A,B,A (matches the sourced
  level-select code); sets $71=$0E. Where/when it is entered naturally is not yet confirmed.
- Area $5F via $D2 patch corrupts the game (bank 14 mapped at $8000, runaway) — do not use as evidence.
