# Round 2 disassembly handoff

Status: complete. Input: pass-001. Checkpoint: pass-002, byte_identical true.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

All 21 region leads were checked again and applied. No code region changed its range. commentary/ was not touched.

## Changed regions
Physical ranges exclude the end. "relabelled" means same range, new role. Machine-readable, with old regions and ids: analysis/disassembly-r2/changes.json.

| CPU | Physical | Kind | Change | Map label | Lead |
|---|---|---|---|---|---|
| 7:FFFA | 131082..131088 | Data | resized | InterruptVectors | r1-vectors |
| 7:EFAE | 126910..126916 | Data | resized | RoomLayoutRoots | r1-room-layout-roots |
| 7:F156 | 127334..127356 | Data | resized | MetatileRoots | r1-metatile-roots |
| 7:F16C | 127356..127358 | Data | relabelled | SideMetatileRoot | r1-metatile-roots |
| 7:F202 | 127506..127528 | Data | resized | AttributeRoots | r1-attribute-roots |
| 7:F218 | 127528..127530 | Data | relabelled | SideAttributeRoot | r1-attribute-roots |
| 5:8435 | 83013..83048 | Data | resized | TopObjects_Area03_Rooms20 | r1-area3-objects |
| 5:88EC | 84220..84221 | Data | relabelled | EmptyObjectList | r1-empty-object-list |
| 3:8000 | 49168..49169 | Data | resized | BankThreeNumber | r1-bank3-head |
| 3:8001 | 49169..49184 | Data | added | ExtraSpritePositions | r1-bank3-head |
| 1:BA28 | 31288..31292 | Data | relabelled | BossMirror | r1-boss-mirror |
| 6:89A6 | 100790..100838 | Data | resized | ShaftStrip_Elevator03_Stop2 | r1-shaft-strips |
| 6:89D6 | 100838..100886 | Data | added | UnlistedShaftStrip_6_89D6 | r1-shaft-strips |
| 6:8A06 | 100886..100934 | Data | added | UnlistedShaftStrip_6_8A06 | r1-shaft-strips |
| 7:D1F7 | 119303..119322 | Data | resized | Str_ShaftPalette | r1-shaft-palette |
| 7:D20A | 119322..119326 | Data | added | PacketAddressSteps | r1-shaft-palette |
| 6:845B | 99435..99455 | Data | resized | ElevatorStopTable | r1-elevator-stops |
| 6:846F | 99455..99485 | Data | added | UnreadElevatorRecords_6_846F | r1-elevator-stops |
| 2:8C84 | 35988..36017 | Data | resized | Area1_Room16 | r1-layout-8ca1 |
| 2:8CA1 | 36017..36046 | Data | added | UnlistedRoomLayout_2_8CA1 | r1-layout-8ca1 |
| 2:B27E | 45710..45731 | Data | resized | Area8_Room37 | r1-layout-b293 |
| 2:B293 | 45731..45759 | Data | added | UnlistedRoomLayout_2_B293 | r1-layout-b293 |
| 3:9074 | 53380..53391 | Data | resized | Sprite44_Step5 | r1-metasprites-907f |
| 3:907F | 53391..53406 | Data | added | UnlistedSprite_3_907F | r1-metasprites-907f |
| 3:908E | 53406..53412 | Data | added | UnlistedSprite_3_908E | r1-metasprites-907f |
| 3:9094 | 53412..53418 | Data | added | UnlistedSprite_3_9094 | r1-metasprites-907f |
| 3:909A | 53418..53424 | Data | added | UnlistedSprite_3_909A | r1-metasprites-907f |
| 3:90A0 | 53424..53442 | Data | added | UnlistedSprite_3_90A0 | r1-metasprites-907f |
| 3:97BF | 55247..55250 | Data | resized | Sprite3A_Step3 | r1-metasprite-97c2 |
| 3:97C2 | 55250..55255 | Data | added | UnlistedSprite_3_97C2 | r1-metasprite-97c2 |
| 6:A68F | 108191..108215 | Text | resized | Msg_JohnMoved | r1-text-tail |
| 6:A6A7 | 108215..108223 | Text | added | UnlistedTextTail_6_A6A7 | r1-text-tail |
| 6:9AF3 | 105219..105223 | Data | resized | FadeScript_2 | r1-fade-tail |
| 6:9AF7 | 105223..105225 | Data | added | UnreadFadeBytes_6_9AF7 | r1-fade-tail |
| 7:F791 | 128929..128973 | Data | resized | AnimationLengths | r1-fill-f7bd |
| 7:F7BD | 128973..128976 | Padding | added | Fill_7_F7BD | r1-fill-f7bd |
| 3:BFDE | 65518..65526 | Data | resized | Str_EndingPresentedBy | r1-fill-bfe6 |
| 3:BFE6 | 65526..65538 | Padding | added | BankThreeFill | r1-fill-bfe6 |
| 7:FFC0 | 131024..131059 | Data | resized | Str_SideViewPalette | r1-fill-ffe3 |
| 7:FFE3 | 131059..131074 | Padding | added | BankSevenFill | r1-fill-ffe3 |
| 6:BFAF | 114623..114629 | Data | resized | WatchtowerAttributes | r1-fill-bfb5 |
| 6:BFB5 | 114629..114690 | Padding | added | BankSixFill | r1-fill-bfb5 |

## Region starts that no longer exist
Their bytes now belong to the neighbouring region above, or to a fill region that starts one byte earlier.

| CPU | Old range | Old label | Lead |
|---|---|---|---|
| 7:FFFE | 131086..131088 | RoomObjectList_7_FFFE | r1-vectors |
| 7:EFAF | 126911..126916 | Table_7_EFAF | r1-room-layout-roots |
| 7:F157 | 127335..127356 | Table_7_F157 | r1-metatile-roots |
| 7:F203 | 127507..127528 | Table_7_F203 | r1-attribute-roots |
| 5:8442 | 83026..83048 | RoomObjectList_5_8442 | r1-area3-objects |
| 7:D209 | 119321..119326 | Table_7_D209 | r1-shaft-palette |
| 3:BFE7 | 65527..65538 | Fill_3_BFE7 | r1-fill-bfe6 |
| 7:FFE4 | 131060..131074 | Fill_7_FFE4 | r1-fill-ffe3 |
| 6:BFB6 | 114630..114690 | Fill_6_BFB6 | r1-fill-bfb5 |

## Renamed regions
4,110 labels in the map are now the commentary names, taken by physical offset from commentary/source; 147 already had their final name. analysis/disassembly-r2/label-map.json lists offset, length, old structural label and new name for all 4,257 regions. Comments, evidence, provenance and ids of regions outside the first table are unchanged.

## For the commentary worker
- Do not copy analysis/state.json straight to commentary/phase1-state.json. overlay/families.py reads the old label prefixes. Use `python3 analysis/disassembly-r2/structural_state.py commentary/phase1-state.json`, then update the other baseline and manifest files as commentary/workflow.md asks.
- A trial build in a scratch copy ran with that file and changed only banks 2, 3, 5, 6 and 7. It did not reproduce the ROM yet: build.py still writes the first byte of the three root tables (7:EFAE, F156, F202) as `.byte <X`; they are now whole `.word` tables. Merge their Low/High names (bank7.txt lines at EFAE/EFAF, F156/F157, F202/F203).
- Move or remove the overlay entries of the starts listed above, and name the 19 added regions. The map labels can be used.
- Open leads: r1-commentary-fixes and r2-cable-car-names (the "belt room" is a cable car).

## Gameplay
Both "fights" left over from round 1 are no fights. State $1E is a cable car ride, state $18 the gangway between train cars. Both were completed with pad input after an artificial start: analysis/disassembly-r2/play2.py, pictures in logs/.

## Open
- The question about EmptyObjectList in analysis/investigation.md.
- Natural play beyond the first area, and the data without a found reference.
- Toolkit: new issue NES-MAP-1 (analysis/toolkit-issues.md).
