# Handoff: round 1 commentary

Status: finished for all currently classified source. The final editorial audit is still pending by design.

## Checkpoint
- Input map: maps/current.json = maps/pass-001-final.json, SHA-256 8d3b3d53c7dc556494fd8ecc75f8b567d6e056a1c92a5b6a3869f9dc397199ba. Map, state and ROM are unchanged.
- Commented source: commentary/source/game.asm. Reading copy: commentary/reading-after.asm.
- Inputs that produce it: tools/commentary/ (README.txt explains the format). Edit those tables, not the source.

## Scope
- Regions reviewed: 1917 of 1917 (640 code, 1217 data, 32 image, 15 padding, 12 text, 1 unknown).
- Units: 838 of 838 (640 code, 198 parts of data regions). There is no independent unit inventory; these are the units defined in this phase.
- "Reviewed" means: code read in full (12,132 instructions); tables and music streams read as decoded values; graphics, maps, screens and room views checked as rendered pictures.
- Summaries in review.json were copied by script from the header comments.

## Verification
- Rebuild with the configured binary: byte identical (commentary/verification.json).
- Naming check (naming_issue in scripts/commentary.py): no address-like names. The final `audit` command was not run.
- No numeric RAM, register or ROM operands remain. About 1,700 immediates stay numeric: counts, coordinates, tile numbers and masks without a named meaning.
- All runtime evidence is from phase 1 and still partly depends on RAM patches. Nothing here proves gameplay behavior beyond that.

## How names and comments were made
- About 975 regions (51%), including all 640 code regions, 866 branch labels and the RAM names: decided by hand after reading.
- About 940 regions (49%), all data: numbered by rule within a series, such as room views, room objects, sprites, sound tracks and envelopes. The series name and format comment were decided by hand.
- Constants and pointer operands: applied by rule from hand-decided tables.

## Examples
- UpdateMissionClock: "Counts the mission clock down once per 60 frames and redraws it. Reaching zero sets GF_TIME_OVER; the digits are held at 00:00."
- ShowScope: "Subtracting the fine position from the sprite position gives smooth movement between tile updates."
- EnemyStart_0: "Starting location of up to 48 enemies: floor in bits 7-6, cell in bits 5-2, side in bits 1-0. $C0 marks an unused entry."

## Suggested map corrections for redirect
The map was not changed. The commentary source splits or renames these places.

| Place | Finding |
| --- | --- |
| 0:$A000 | Labelled FacadeMap in the map evidence, but it is the street map. |
| 0:$AB80-$BE53 | Resolves INV-03: 4096-byte 64x64 facade map, then 181 four-byte metatiles from $BB80. The 20 bytes at $BE40 are metatiles $B0-$B4, the bottom row of the open window. |
| 4:$9AD9, 4:$A4AC | Resolves INV-05: ends of searchlight paths 1 and 4. The "StreetCols" regions are movement paths ($D0 $D0 pause, $80 restart). |
| 6:$8072-$8BED | The "FloorMap" regions are 15 dissolve patterns of 7 frames x 14 rows x 16 bits. |
| 0:$8C91 | 7 pointers and 35 title-letter sprites in one region. |
| 5:$8C2D | One pointer and seven 52-byte rope layouts in one region. |
| 6:$A685 | 192 pointers and 151 visibility lists in one region. |

## Structural questions, most useful first
1. Apply the corrections above. The evidence is static and complete enough.
2. Is another mode missing? 7:$D4FF SelectControlStyle has no caller and sets $EC, while the command map always sets it to 1. That makes ReadMapDirectionControls (6:$92F7) unreachable in practice. A write watch on $EC would check this.
3. 7:$C468 DrawMetaspriteById reads tables at $C5B8 and $C6B8, which now hold code. 7:$F65D expects a second far-call table at $8020. Both look like leftovers; neither should be used as evidence for data.
4. 6:$A54B (INV-04): still no consumer. A read trace in the interior would be needed.
5. Transition patterns other than number 2, sounds 8-13, 15, 17-20, 24 and 28, and GF_EXTRA_SPRITES: is there any selector, or are they unused?
6. 7:$C2D5: unchanged, no new evidence.
7. Code after unconditional exits at 7:$EF39, $EF5E, $F3C1 and $F3CF: alternate entries without a caller, or dead?

## Remaining
- Commentary ranges: none for the current map. After a map change, prepare the affected regions again and rebuild.
- Meanings still open: commentary/uncertainties.md.
- No toolkit defects were found in this phase.
