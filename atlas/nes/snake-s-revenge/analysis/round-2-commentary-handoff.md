# Round 2 commentary handoff

Status: complete. Input checkpoint: pass-002. Classification, maps, state.json and ROM unchanged.

- Source: commentary/source, byte-identical on a fresh verify (commentary/verification.json). Reading copy commentary/reading-after.asm refreshed. `python3 commentary/overlay/build.py build` repeats the same files.
- Previous commentary: complete copy in analysis/round-1/commentary, compared by hash before the original was replaced.
- review.json: 4,257 regions, all with summary and source lines; 1,778 of them family members reviewed by format only. editorial_audit is pending.
- Both ready leads, r1-commentary-fixes and r2-cable-car-names, are consumed.

## What changed
- New and changed regions named; notes about split or misclassified regions removed.
- Corrected after checking the code: status bits, ObjectWeaponMask index, door cards, cable car, several heading lists, raster split modes, the eight briefing and ending texts (their round 1 names were attached to the wrong texts), searchlight alarm, rocket and thrower guards, weapons after a menu, boss defeat with other enemies left.
- About a dozen new constant sets, next-step remarks beside stored state numbers, and fall-through remarks at region ends.
- The enum rule no longer turns bit masks into identifiers (round 1 printed EQUIP_CARD_NINE for the mask $07).

## Names that differ from maps/current.json
The map was left alone. 70 regions need the commentary name; ranges exclude the end. Some names contain the address in the map on purpose; in the commentary they do not.

| CPU | Physical | Map label | Commentary name |
|---|---|---|---|
| 0:BAA1 | 15025..15045 | MoveHatchWithBelt | MoveHatchWithCar |
| 0:BAB5 | 15045..15065 | MoveHatchBaseWithBelt | MoveHatchBaseWithCar |
| 0:BBDF | 15343..15364 | StartBeltAlarmMusic | StartCableCarAlarmMusic |
| 3:8323 | 49971..50056 | DrawSparkSprites | DrawSkyDots |
| 3:A221 | 57905..57915 | MessagesBeforeTrainBoss | MessagesBeforeDyingAgent |
| 3:BC47 | 64599..64602 | EndingTextSix | EndingPeaceText |
| 3:BC97 | 64679..64682 | EndingTextFour | EndingTurnerText |
| 3:BCAE | 64702..64705 | EndingTextFive | EndingMyerText |
| 3:BF66 | 65398..65409 | Str_Credit_26 | Str_CreditAkamatsu |
| 3:BF71 | 65409..65421 | Str_Credit_27 | Str_CreditYamashita |
| 3:BF7D | 65421..65429 | Str_Credit_28 | Str_CreditOkuda |
| 3:BF85 | 65429..65439 | Str_Credit_29 | Str_CreditFukuoka |
| 3:BF8F | 65439..65448 | Str_Credit_2A | Str_CreditNozaki |
| 3:BF98 | 65448..65459 | Str_Credit_2B | Str_CreditFujimoto |
| 3:BFA3 | 65459..65467 | Str_Credit_2C | Str_CreditOgura |
| 4:B427 | 78903..78907 | EquipIcon_CardTwo | EquipIcon_KeyCard |
| 5:B6E6 | 95990..96286 | BeltRoomPlayerTest | CableCarPlayerTest |
| 5:B9BB | 96715..96718 | BeltRooms | CableCarRooms |
| 5:B9BE | 96718..96727 | DrawBeltRoom | DrawCableCar |
| 5:B9C7 | 96727..96733 | DrawBeltRoomTable | DrawCableCarTable |
| 5:B9CD | 96733..96758 | DrawBeltRoomTiles | DrawCableCarTiles |
| 5:B9E6 | 96758..96818 | SetBeltRoomCollision | SetCableCarCollision |
| 5:BA22 | 96818..96989 | StartBeltRoom | StartCableCar |
| 5:BACD | 96989..97053 | BeltObjectStart | SkyDotStart |
| 5:BB0D | 97053..97056 | BeltRoomDistance | CableCarDistances |
| 5:BB10 | 97056..97112 | UpdateBelt | UpdateCableCar |
| 5:BB48 | 97112..97134 | MoveBeltObjects | MoveSkyDots |
| 5:BB5E | 97134..97162 | CountBeltDistance | CountCableCarDistance |
| 5:BB7A | 97162..97213 | ScrollBeltRoom | ScrollCableCar |
| 5:BBAD | 97213..97253 | DrawBeltAttributes | DrawCableCarAttributes |
| 5:BBD5 | 97253..97282 | BeltRoomAttributes | CableCarAttributes |
| 5:BBF2 | 97282..97290 | BeltRoomPages | CableCarPages |
| 5:BBFA | 97290..97300 | BeltRoomPage_0 | CableCarPage_0 |
| 5:BC04 | 97300..97342 | BeltRoomPage_1 | CableCarPage_1 |
| 5:BC2E | 97342..97425 | BeltRoomPage_2 | CableCarPage_2 |
| 5:BC81 | 97425..97516 | BeltRoomPage_3 | CableCarPage_3 |
| 6:951E | 103726..103732 | BriefingRevealBlueprint | RevealSecondPortrait |
| 6:9524 | 103732..103792 | BriefingRevealPortrait | RevealFirstPortrait |
| 6:9595 | 103845..103854 | StartIntroTextSeven | StartSolidSnakeText |
| 6:959E | 103854..103858 | StartIntroTextThree | StartMissionText |
| 6:95A2 | 103858..103867 | StartIntroTextTwo | StartMetalGearText |
| 6:95AB | 103867..103876 | StartIntroTextOne | StartNickMyerText |
| 6:95B4 | 103876..103883 | StartIntroTextZero | StartJohnTurnerText |
| 6:965E | 104046..104117 | IntroText_EndingUnitedNations | IntroText_TurnerMissing |
| 6:96A5 | 104117..104191 | IntroText_EndingPeace | IntroText_MyerPromoted |
| 6:96EF | 104191..104275 | IntroText_EndingAfterEscape | IntroText_JohnTurner |
| 6:9743 | 104275..104352 | IntroText_EndingTankDefeat | IntroText_NickMyer |
| 6:9790 | 104352..104543 | IntroText_BriefingMission | IntroText_MetalGearTwo |
| 6:984F | 104543..104776 | IntroText_EndingNewsflash | IntroText_Mission |
| 6:9938 | 104776..104856 | IntroText_BriefingScoop | IntroText_WorldPeace |
| 6:9988 | 104856..104979 | IntroText_EndingTopSecret | IntroText_SolidSnake |
| 7:CCDF | 117999..118008 | MaskObject | EnableMovement |
| 7:CCE8 | 118008..118017 | UnmaskObject | DisableMovement |
| 7:D7B5 | 120773..120812 | State1E_BeltRoomSetup | StateCableCarSetup |
| 7:D7DC | 120812..120825 | StateBeltRoomDraw | StateCableCarDraw |
| 7:D7E9 | 120825..120837 | State20_BeltRoomPlay | StateCableCarPlay |
| 2:8CA1 | 36017..36046 | UnlistedRoomLayout_2_8CA1 | Area1_UnlistedRoom |
| 2:B293 | 45731..45759 | UnlistedRoomLayout_2_B293 | Area8_UnlistedRoom |
| 3:907F | 53391..53406 | UnlistedSprite_3_907F | UnlistedSprite_A |
| 3:908E | 53406..53412 | UnlistedSprite_3_908E | UnlistedSprite_B |
| 3:9094 | 53412..53418 | UnlistedSprite_3_9094 | UnlistedSprite_C |
| 3:909A | 53418..53424 | UnlistedSprite_3_909A | UnlistedSprite_D |
| 3:90A0 | 53424..53442 | UnlistedSprite_3_90A0 | UnlistedSprite_E |
| 3:97C2 | 55250..55255 | UnlistedSprite_3_97C2 | UnlistedSprite_F |
| 6:846F | 99455..99485 | UnreadElevatorRecords_6_846F | UnreadElevatorRecords |
| 6:89D6 | 100838..100886 | UnlistedShaftStrip_6_89D6 | ShaftStrip_Unlisted_A |
| 6:8A06 | 100886..100934 | UnlistedShaftStrip_6_8A06 | ShaftStrip_Unlisted_B |
| 6:9AF7 | 105223..105225 | UnreadFadeBytes_6_9AF7 | UnreadFadeBytes |
| 6:A6A7 | 108215..108223 | UnlistedTextTail_6_A6A7 | UnlistedTextTail |
| 7:F7BD | 128973..128976 | Fill_7_F7BD | AnimationLengthsFill |

## For redirect
No new structural question. Open points are in commentary/uncertainties.md: 18 fragments without a found caller, titleChoice without a reader, and 4:867A, where the game compares the area instead of the room.

## Not verified by play
Sounds, the looks of most objects, and the behaviour described only from code. AREA_ names are descriptions.
