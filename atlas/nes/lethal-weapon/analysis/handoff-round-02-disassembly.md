# Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint: maps/round-02.json, generated/round-02, analysis/round-02-verification.json (byte_identical true).
Input: round-01. Regions: 587 -> 588. Code, Image and Padding totals unchanged; Data 98722 -> 98721, Text 580 -> 581.

## For commentary
- Every region not listed under "removed"/"added" keeps its range, kind, label, comment and views: carry its review by range.
- Region ids were all renumbered. Do not match by id.
- Only these three ranges need new review:
  - 62419+18 Data: nine low, nine high pointer bytes.
  - 62437+1 Data: $FF. Use as an empty caption is an inference from the live EmptyText at $A073.
  - 62438+258 Text: nine captions, no game over text.
- The bank 3 data entry in tools/notes needs the same split. It was not edited here.
- Evidence changes below also bear on the text corrections in analysis/redirect/round-01/handoff.md section 2.
- Map labels were kept stable; the redirect's suggested names are for the commentary source.
- 12 code regions change provenance Static -> Observed from artificial fetches only.

## Exact map diff, round-01 to round-02
Tuples are (physical offset, length). "fields" lists changes in kind, provenance, label, comment, views or confidence.
"counts_only" lists regions whose evidence differs only in the fetched instruction count.
"evidence" shows the full new text; the old text is in maps/round-01.json.

```
== removed 2
   (62419, 20, 'Data', 'StaleTextPtrs')
   (62439, 257, 'Text', 'StaleStageTexts')
== added 3
   (62419, 18, 'Data', 'StaleTextPtrs')
   (62437, 1, 'Data', 'StaleEmptyText')
   (62438, 258, 'Text', 'StaleStageTexts')
== fields 12
   ((119525, 90), 'Sub_7_D2D5', [('provenance', 'Static', 'Observed')])
   ((120355, 45), 'Sub_7_D613', [('provenance', 'Static', 'Observed')])
   ((126052, 11), 'Sub_7_EC54', [('provenance', 'Static', 'Observed')])
   ((126244, 31), 'Sub_7_ED14', [('provenance', 'Static', 'Observed')])
   ((127173, 4), 'Sub_7_F0B5', [('provenance', 'Static', 'Observed')])
   ((127244, 8), 'Sub_7_F0FC', [('provenance', 'Static', 'Observed')])
   ((127252, 14), 'Sub_7_F104', [('provenance', 'Static', 'Observed')])
   ((127274, 4), 'Sub_7_F11A', [('provenance', 'Static', 'Observed')])
   ((127291, 12), 'Sub_7_F12B', [('provenance', 'Static', 'Observed')])
   ((127303, 68), 'Sub_7_F137', [('provenance', 'Static', 'Observed')])
   ((127371, 22), 'Sub_7_F17B', [('provenance', 'Static', 'Observed')])
   ((127393, 9), 'Sub_7_F191', [('provenance', 'Static', 'Observed')])
== evidence 9
   ((57754, 1498), 'StaleMapResidueA', 'Non-code: byte-identical to the last 1498 bytes of StaleMap3, i.e. the end of a second copy whose cells would start at $9B34 (map slot 2); its start is overwritten by the end-screen metatiles, code and text. Not selected by any traced screen (all $68=3 screens use map slot 1)')
   ((59254, 3120), 'StaleMap3', '240x13 map-format cells at third map slot; no traced screen selects it. Early draft of the level 2 stage 2 (gardens) map: 1201 of 3120 cells equal L2S2_Map in place, next-best map 370 (L2S1)')
   ((91907, 63), 'NibbleTableResidue', 'Non-code: equals the last 39 then the last 24 bytes of HexHighNibbleTiles; consistent with the ends of two older placements of that table. Unreferenced')
   ((114626, 65), 'Bank6_TailResidue', '65 bytes after the fifteenth 1042-entry script array: its last 30 entries again (also equal to the last 30 of Script_AggroX), then its last 15 entries twice, then five $00. Residue, consistent with a longer older script; beyond the last record index 1041, no references found. Not instruction-like')
   ((120862, 8), 'SmallTableUnreferenced', '00 00 00 01 02 03 04 05 between a pointer table and code; equals max(0, n-2) for n 0-7; non-code (starts BRK), no consumer found')
   ((217104, 4096), 'Chr21_Tiles', '4 KiB MMC1 CHR bank 21; CHR ROM is not CPU-addressable, so it cannot be executable code. 2bpp 8x8 tiles, recognizable art when rendered (scenery, text, sprites). PPU tile fetches observed: none sampled. Byte-identical to CHR bank 20')
   ((221200, 4096), 'Chr22_Tiles', '4 KiB MMC1 CHR bank 22; CHR ROM is not CPU-addressable, so it cannot be executable code. 2bpp 8x8 tiles, recognizable art when rendered (scenery, text, sprites). PPU tile fetches observed: none sampled. Byte-identical to CHR bank 20')
   ((249872, 4096), 'Chr29_StaleProgramResidue', '4 KiB MMC1 CHR bank 29; CHR ROM is not CPU-addressable, so it cannot be executable code. Not tile art: CPU $D000-$DFFF of an older build of fixed PRG bank 7 (banks 29-30 together $D000-$EFFF). With base $D000, 54 of 80 in-range JSR targets follow an RTS or JMP, next-best page base 6; long runs equal the current bank in the same order ($DB0B=$DD07 130 bytes, $EE84=$F030 112 bytes). No CHR selection found. Classified by role as data')
   ((253968, 4096), 'Chr30_StaleProgramResidue', '4 KiB MMC1 CHR bank 30; CHR ROM is not CPU-addressable, so it cannot be executable code. Not tile art: CPU $E000-$EFFF of an older build of fixed PRG bank 7 (banks 29-30 together $D000-$EFFF). With base $D000, 54 of 80 in-range JSR targets follow an RTS or JMP, next-best page base 6; long runs equal the current bank in the same order ($DB0B=$DD07 130 bytes, $EE84=$F030 112 bytes). No CHR selection found. Classified by role as data')
== counts_only 27
   ((119459, 66), 'Sub_7_D293', '24/27 -> 25/27')
   ((119525, 90), 'Sub_7_D2D5', '0/36 -> 24/36')
   ((120355, 45), 'Sub_7_D613', '0/18 -> 18/18')
   ((121252, 225), 'Sub_7_D994', '83/95 -> 86/95')
   ((122903, 14), 'Sub_7_E007', '4/5 -> 5/5')
   ((123823, 56), 'Sub_7_E39F', '21/27 -> 24/27')
   ((124201, 124), 'Sub_7_E519', '21/50 -> 24/50')
   ((124372, 162), 'Sub_7_E5C4', '63/69 -> 69/69')
   ((124561, 32), 'Sub_7_E681', '12/14 -> 14/14')
   ((124772, 54), 'Sub_7_E754', '15/22 -> 21/22')
   ((124826, 47), 'Sub_7_E78A', '14/18 -> 16/18')
   ((125964, 88), 'Sub_7_EBFC', '10/36 -> 23/36')
   ((126052, 11), 'Sub_7_EC54', '0/4 -> 4/4')
   ((126074, 51), 'Sub_7_EC6A', '19/20 -> 20/20')
   ((126244, 31), 'Sub_7_ED14', '0/13 -> 13/13')
   ((126275, 54), 'Sub_7_ED33', '3/22 -> 20/22')
   ((126516, 294), 'Sub_7_EE24', '86/129 -> 129/129')
   ((126810, 186), 'Sub_7_EF4A', '37/82 -> 82/82')
   ((127173, 4), 'Sub_7_F0B5', '0/2 -> 2/2')
   ((127244, 8), 'Sub_7_F0FC', '0/3 -> 3/3')
   ((127252, 14), 'Sub_7_F104', '0/6 -> 6/6')
   ((127274, 4), 'Sub_7_F11A', '0/2 -> 2/2')
   ((127291, 12), 'Sub_7_F12B', '0/5 -> 5/5')
   ((127303, 68), 'Sub_7_F137', '0/30 -> 30/30')
   ((127371, 22), 'Sub_7_F17B', '0/10 -> 4/10')
   ((127393, 9), 'Sub_7_F191', '0/4 -> 4/4')
   ((127402, 19), 'Sub_7_F19A', '7/9 -> 9/9')
```
Reproduce: python3 tools/mapdiff.py maps/round-01.json maps/round-02.json

## Coverage
6292/7457 mapped instructions, 3804 natural. One further fetch is $F8FA, the entry inside the BIT operand at $F8F9.
263 artificial-only offsets were added from the redirect run; the natural set is unchanged.

## Outstanding
- PIDs 2039013 and 2041926 still run and scratch/ is not cleaned. The cleanup was denied by the permission system
  and was not attempted again.
- No unknown bytes and no open boundary lead. Q1-Q3 stay exhausted (semantics only).
- Toolkit: no issue found.
