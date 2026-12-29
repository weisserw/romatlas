# Round 3 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint: pass-005 (maps/pass-005.json, byte_identical true, map.validate ok). Rebaseline commentary on it. The commentary still describes pass-003.

| step | checkpoint | regions changed | labels | comments | evidence texts |
|---|---|---|---|---|---|
| redirect's name list | pass-004 | 154 | 51 replaced, 1 removed | 26 | 101 |
| check of all CHR blocks | pass-005 | 24 | 7 replaced | 24 | 0 |

Bounds, kinds, provenance and views are the same in pass-003, pass-004 and pass-005. The 2118 labels are unique and none contains the address of its region. Old and new texts: analysis/tools/label_sync.json and analysis/tools/chr_sync.json; `build_map.py apply` reads both.

## For commentary: source renames
| place | source now | new name |
|---|---|---|
| CHR $08-$0B | ChrPageBorderAndEndings | ChrStageSelectPage |
| CHR $22-$23 | ChrConveyorPhaseA | ChrFlamesAndWheelsPhaseA |
| CHR $26-$27 | ChrConveyorPhaseB | ChrFlamesAndWheelsPhaseB |
| CHR $2A-$2B | ChrConveyorPhaseC | ChrFlamesAndWheelsPhaseC |
| CHR $2E-$2F | ChrConveyorPhaseD | ChrFlamesAndWheelsPhaseD |
| CHR $5E | ChrMapHeroStatue | ChrLastAreaPicture |
| CHR $70 | ChrCommonWithWreck | ChrCommonWithDroneThrower |
| CHR $74 | ChrCommonWithFire | ChrCommonWithSplash |
| $0F:E20F | AnimateEndingWater | AnimateEndingBackground |

AnimateEndingWater is used in fixed-engine.asm and in the state table of fixed-game-states.asm. FadeWaterAndDrawFigure is a source-only name with the same error; FadeAndDrawEndingFigure would fit. The names also stand in commentary/tools/notes/chr.txt and bank0F.txt.

## For commentary: texts to correct in chr-graphics.asm
| CHR banks | wrong now | shown or used |
|---|---|---|
| $08-$0B | border of the ranking, continue and stage-clear pages, STAGE CLEAR | frames, STAGE SELECT heading and pictures of areas A to E of the area selection page; the empty half stays as described |
| $0C-$0F | rubble and explosion shapes | hero statue and warp light, introduction flames and debris, warp-out figure, READY? GO!!, unmasked last boss |
| $10-$1F | area pictures; ending skyline in two water phases; portrait | no area pictures; $18 is the skyline with THE END; $1A and $1E are the cheering crowd and the fire in two phases; $1C-$1D are sprites of the whole standing hero |
| $22-$2E | conveyor belts | flames, gear wheels, a large valve wheel, lamps, shop panels |
| $5E | hero figure and pedestal | picture of the last area, a rocket |
| $70 | small machine parts | the machine that throws drones, and its drones |
| $72 | crawler in rolling frames | an upright two-legged machine in three leg positions, and the running soldier |
| $74 | rising flames | the water splash |
| $77 | fallen trooper and hatch parts | the gunner of the wall openings |
| $7A | splash | rocket with its explosion; also the laser emitter and spiked ball |
| $7E | engine flames | lower arms that fold out when it fires |

Incomplete, not wrong; worth adding:
- $00: machinery border of the text pages. $02: ruins silhouette. $06: also used by the last staff-roll picture.
- $2C: boulders. $32-$3E: the belts of the conveyor floors in area B.
- $58: the blade robot's crouching slash. $63: pieces of a standing figure without a known user. $6E: the last boss with folded arms.
- $73: shield trooper, laser emitter, spiked ball. $7B: shield trooper.

## For commentary: texts in other files
1. $03:BF94 BitMasksHighFirst: the index is the low three bits of a metatile id, not a column.
2. $0F:FAD9 IrqFiveBandScroll: the ranking page uses it too.
3. $06:84D6 PlaceShotAhead: when no slot is free, the callers' write reaches StageEventCounter.
4. $0F:E155, $0F:E20F and the texts near FadeWaterAndDrawFigure: the picture shows a crowd and a fire, not water.
5. $09:AA7F AnimateBackgroundBankA: no conveyors in these banks.
6. $03:ADD3 Obj_FloorCrawler and Anim_CrawlerRoll: the figure stands on two legs. "Rolls" is not shown; the movement along the floor is right.
7. $06:82E7 may keep its source name for the first record. $0C:8CB1 has no map label now, which agrees with the local label @loop.
8. Remove the settled label differences from commentary/uncertainties.md.

## Special cases of the name list
- $06:82E7 keeps EndingTextRecords: all 31 pointers of the table before it lie inside the block, the first at its start.
- $0C:8CB1 has no label: only the loop's own branch refers to it; callers enter at $0C:8CAF.
- CHR $11:A000 is ChrStageSelectPage: apart from the graphics test only that page selects bank $08.

## How it was checked
- Name list: all 52 names against code, data or tiles. Code longer than about 130 bytes was read only at its beginning. The calling situations of PlayPlayerActionAnimation and the parameters in RobotShotParameters were taken from redirect.
- CHR: all 87 regions, 83 of them for the first time. Every sheet was drawn and read, sprite banks also through their metasprite records (analysis/disassembly/round-3-chr/). Users: bank writes in code, stage records, animation tables, object definitions, raw-tile draws.

## Open
- No classification question.
- Names such as commando, ape or brute describe the look; the game gives no names. The animation names used to find users come from the source.
- The standing figure in bank $63 has no known user.
- The evidence text of CHR bank $04 also names the ending; only $0E:CCAE selects this bank. Evidence texts were not to be changed in this batch.
- Map label Obj_FloorCrawler and source label ChrCrawler were kept, although the machine has legs.
- Toolkit: no new issues (analysis/toolkit-issues.md).
