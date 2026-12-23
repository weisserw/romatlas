# Commentary uncertainties

"Not found" means a static search of all code and tables, supported by partial execution.
Nothing here blocks reading the source. CPU addresses are in the bank's usual window.
Evidence for the closed items: analysis/redirect/r1-open-questions/result.md.

## Closed in round 1
"Natural" runs used only the controller. "Assisted" runs chose the level, and sometimes the
cursor or slot, by writing RAM. "Artificial" runs changed other RAM as well.

| Question | Answer | Kind |
|---|---|---|
| Rating on the briefing | Missing for Tricky, Taxing and Mayhem, as the arithmetic predicts | natural |
| Digger on states above mining | Used up without digging. In the trap states it also moves the height-table index | artificial; the late press is static only |
| Shrug to builder or basher | Builder: one wrong tile for one step. Basher: none | artificial and static |
| Explosions | Class 2 erased, class 1 kept, in tilesets 2-5 | artificial |
| States 12, 20, 21 | Behave as commented | assisted |
| Triggered trap | A collapsing floor. The earlier comment, which blamed a deadly tile, was wrong | assisted |
| Metasprite44 | Nine bytes. The count of 4 is an error in the data; no script uses it | static |

## Open
1. Explosions in tileset 1 were not observed: the test lemming fell off the map.
2. UnreferencedStartFalling (bank 7 $D4F0) equals code in the digger. It looks like a leftover
   from a copied miner routine; no reference found.

## Purpose only probable
- The four background-priority sprites at the left of the title probably hide the second actor
  where it enters behind the scenery. Seen in code, not tested by removing them.
- zCutFrameCounter is counted by both cutscene NMI handlers; no reader found.
- Level records name a flame tile set for Fun 17, Taxing 11 and Mayhem 2. Flames were seen
  in the Fun 17 capture only.
- Tile $C2 is refused by climbers in Mayhem 4 (special case in CheckClimbPath). The
  reason for the exception is not visible in the data.

## No known caller or user
- MusicIsPlaying, the stop-effect entry, and MusicStop from outside the driver; sound
  effects 2, 7, 11.
- Patterns 49, 57, 70, 76, 88, 94.
- The second copies of the mapper and reset stubs, StaleResetFragment.

## Data of unknown origin
- Every byte of BuildResidueBank0 to 4 equals known data. In BuildResidueBank5 the last 104
  bytes have no source.
- Also without a source: BuildResidueBeforeCutscene (485 bytes), BuildResidueBank6 after the
  palette fragments, BuildResidueBank7 (779) and the stub gaps (23 each). No code at any
  alignment and no reader. BuildResidueBank7 and the gaps are the same in the older image.
- StaleProgramImageInChr is one edit older than bank 7: it still has menu block $B3.

## Outside the code
- US release of 1992 is well supported by the ending text, the clock rate and published release
  data, but not proven. No second dump was compared.
