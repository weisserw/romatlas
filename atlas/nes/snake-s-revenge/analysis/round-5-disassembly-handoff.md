# Round 5 disassembly handoff

Status: complete. Input: pass-004. Checkpoints: pass-005 (scene names) and pass-006 (digits), both byte_identical true. Use pass-006.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

From pass-004 to pass-006, 46 labels and 88 comments changed. All 4,257 regions keep id, bounds, kind, provenance, confidence, evidence and views. commentary/ was not touched.
Combined list by address, with old and new comments, character tables and constants: analysis/disassembly-r5/combined-pass-004-to-006.json.

| CPU | Physical | Old | New | Evidence |
|---|---|---|---|---|
| 0:91CA | 4570..4606 | SoundDeparture_FxPulse | SoundSnakeArm_FxPulse | code |
| 0:91EE | 4606..4631 | SoundDeparture_FxNoise | SoundSnakeArm_FxNoise | code |
| 0:9590 | 5536..5583 | SoundRotor_FxPulse | SoundSnakePicture_FxPulse | code |
| 3:B822 | 63538..63545 | ShowPasswordText | ShowPasswordPicture | code |
| 3:BC61 | 64625..64635 | EndingPatchRows | EndingAttributeAddresses | text or data |
| 3:BCB1 | 64705..64725 | EndingBeginPortrait | EndingBeginPortraitFade | code |
| 3:BCC5 | 64725..64728 | EndingShowPortrait | EndingRunPortraitFade | code |
| 3:BD27 | 64823..64828 | EndingLogoFade | EndingStaffWordFade | code |
| 3:BD3B | 64843..64868 | EndingLastText | EndingChangeFace | picture |
| 3:BE0E | 65054..65059 | EndingStaffHeader | EndingSpecialThanks | code |
| 3:BF40 | 65360..65398 | Str_StaffHeader | Str_SpecialThanks | picture |
| 3:BFAB | 65467..65518 | Str_EndingFarewell | Str_EndingPresentedBy | picture |
| 3:BFDE | 65518..65526 | Str_EndingPresentedBy | Str_EndingStaffWord | text or data |
| 4:B31B | 78635..78641 | EquipName_CardTwo | EquipName_CardOne | picture |
| 4:B321 | 78641..78647 | EquipName_CardThree | EquipName_CardTwo | picture |
| 4:B327 | 78647..78653 | EquipName_CardFour | EquipName_CardThree | picture |
| 4:B32D | 78653..78659 | EquipName_CardFive | EquipName_CardFour | picture |
| 4:B333 | 78659..78665 | EquipName_CardSix | EquipName_CardFive | picture |
| 4:B339 | 78665..78671 | EquipName_CardSeven | EquipName_CardSix | picture |
| 4:B33F | 78671..78677 | EquipName_CardEight | EquipName_CardSeven | picture |
| 4:B345 | 78677..78683 | EquipName_CardNine | EquipName_CardEight | picture |
| 6:93C5 | 103381..103426 | BriefingPicture | BriefingBegin | code |
| 6:9790 | 104352..104543 | IntroText_MetalGearTwo | IntroText_MetalGearOne | picture |
| 6:9A31 | 105025..105085 | Str_BriefingSign | Str_BriefingArmLowered | picture |
| 6:9A75 | 105093..105142 | BriefingDeparture | BriefingSnakeArmMoves | picture |
| 6:9AF9 | 105225..105288 | BriefingHelicopterScene | BriefingSnakeScene | picture |
| 6:9B38 | 105288..105304 | BriefingClearSign | BriefingTextEndColour | picture |
| 6:9B52 | 105314..105346 | BriefingFadeIn | BriefingStartColourCycle | picture |
| 6:9FF0 | 106496..106752 | Screen_BriefingHelicopter | Screen_BriefingSnake | picture |
| 6:A4B0 | 107712..107715 | Msg_GotCardTwo | Msg_GotCardOne | picture |
| 6:AA22 | 109106..109109 | Msg_GotCardThree | Msg_GotCardTwo | text or data |
| 6:AA25 | 109109..109112 | Msg_GotCardFour | Msg_GotCardThree | text or data |
| 6:AA28 | 109112..109115 | Msg_GotCardFive | Msg_GotCardFour | text or data |
| 6:AA2B | 109115..109118 | Msg_GotCardSix | Msg_GotCardFive | text or data |
| 6:AA2E | 109118..109121 | Msg_GotCardSeven | Msg_GotCardSix | text or data |
| 6:AA31 | 109121..109124 | Msg_GotCardEight | Msg_GotCardSeven | text or data |
| 6:AA34 | 109124..109127 | Msg_GotCardNine | Msg_GotCardEight | picture |
| 6:AA37 | 109127..109170 | Msg_MetalGearThreePower | Msg_MetalGearTwoPower | picture |
| 6:B7C1 | 112593..112612 | Str_WhiteFadeA | Str_DarkFadeA | text or data |
| 6:B7D4 | 112612..112631 | Str_WhiteFadeB | Str_DarkFadeB | text or data |
| 6:B7E7 | 112631..112650 | Str_WhiteFadeC | Str_DarkFadeC | text or data |
| 6:B835 | 112709..112743 | LastBlastMusic | LastBlastDarkenMetalGear | code |
| 6:B866 | 112758..112786 | LastBlastText | LastBlastDrawWreck | picture |
| 7:D107 | 119063..119089 | Str_EndingLogo | Str_EndingFaceChange | picture |
| 7:D1E4 | 119284..119303 | Str_BriefingPalette | Str_CableCarPalette | code |
| 7:F7E0 | 129008..129039 | SoundDeparture_Pulse2 | SoundSnakeArm_Pulse2 | code |

Rename by address, not by search and replace: Str_EndingPresentedBy and all card names except the first and the last also exist as old names of another address.

- 6:9B38: the attribute cell covers the full stop of the last text line and gives it the text colour; it does not belong to the arm.
- Str_EndingFaceChange: the last step changes the eye and mouth of the face behind the credits. The Konami logo belongs to the PRESENTED BY string.

## Digits
Tile n is digit n-1 for n = 1 to 10. Tile 0 is blank. This holds in all five font banks:

| Font | CHR 4 KiB bank | Letter A | Evidence |
|---|---|---|---|
| messages | 0 | $21 | picture: key card #1 and #8, METAL GEAR 2 IS 7 TIMES |
| weapon and equipment pages, status bar | 0 (MenuPageStart sets chrBank1 to 0) | $21 | picture: CARD1 to CARD8; the code adds 1 to each digit of a count |
| transceiver and password | 8 | $0B | picture: keyboard 0 to 9 |
| title | 9 | $21 | picture: 1990; the other digits from the tiles |
| credits | 10 | $10 | tiles only; no digit is used |
| briefing, attract mode, first part of the ending | 31 | $10 | picture: METAL GEAR 1, OPERATION 747, 226 TONS |

## Other characters
The old map decoder showed several characters as a point and the exclamation mark as a colon or the question mark as an exclamation mark. It also lost the last characters of some texts. The map texts are now read again with the tables in the JSON file; the letters were the same everywhere except one added D (below).

For the decoder of the commentary (PUNCT and chars() in commentary/overlay/families.py, used by build.py):
- digits: str(c-1) for c = 1 to 10. $0A is 9; it now prints as <0A>. In the radio font 0 is a blank, not the digit 0.
- message code $3B is "I GOT KEY CARD #": the # (tile $11) is missing.
- briefing code $FD writes the letter D of "ALL ANGLES AND" before the new line.
- the remaining punctuation agrees with the tiles.

## Constants and comments for the commentary worker
| Old | New |
|---|---|
| EQUIP_CARD_TWO | EQUIP_CARD_ONE |
| EQUIP_CARD_THREE | EQUIP_CARD_TWO |
| EQUIP_CARD_FOUR | EQUIP_CARD_THREE |
| EQUIP_CARD_FIVE | EQUIP_CARD_FOUR |
| EQUIP_CARD_SIX | EQUIP_CARD_FIVE |
| EQUIP_CARD_SEVEN | EQUIP_CARD_SIX |
| EQUIP_CARD_EIGHT | EQUIP_CARD_SEVEN |
| EQUIP_CARD_NINE | EQUIP_CARD_EIGHT |
| MSG_GOT_CARD_TWO | MSG_GOT_CARD_ONE |
| MSG_GOT_CARD_THREE | MSG_GOT_CARD_TWO |
| MSG_GOT_CARD_FOUR | MSG_GOT_CARD_THREE |
| MSG_GOT_CARD_FIVE | MSG_GOT_CARD_FOUR |
| MSG_GOT_CARD_SIX | MSG_GOT_CARD_FIVE |
| MSG_GOT_CARD_SEVEN | MSG_GOT_CARD_SIX |
| MSG_GOT_CARD_EIGHT | MSG_GOT_CARD_SEVEN |
| MSG_GOT_CARD_NINE | MSG_GOT_CARD_EIGHT |
| MSG_METAL_GEAR_THREE_POWER | MSG_METAL_GEAR_TWO_POWER |

- Constants made from the first 29 names too: SND_ROTOR, SND_DEPARTURE, STR_WHITE_FADING_*, STR_BRIEFING_PALETTE, STR_ENDING_LOGO and others.
- Name lists MESSAGES, INTRO and EQUIP in families.py; the item names in the room object lists of bank 5 come from EQUIP.
- Card numbers: bank1.txt 8DE4 (key card 1, not 2), bank4.txt 94AF and PtrTable_RoomSpots in families.py (card number less 1, not 2), bank6.txt A3D9 ("I GOT KEY CARD #").
- Metal Gear 2, not 3: bank6.txt 9231 and BAF4, symbols.txt AREA_HANGAR, CHR bank 26 in families.py. Metal Gear 1, not 2: notes.txt 6:95A2.
- notes.txt 3:BC47 operation 747; 3:BCAE three ranks.
- Labels that exist only in the commentary: BriefingDeparture_rotor, EndingStaffHeader_queue and BriefingTextFromBankThree (7:C6A5 block), which runs FadeByScript and prints no text.
- Wrong comments: 3:BD3B (logo), 6:9B38 (blank area below the arm), 3:B822 (area behind the password).

## Runs
Briefing by Start presses, attract mode by waiting, password keyboard through CONTINUE. Ending, password display, messages, destroyed Metal Gear and the full equipment page by RAM edits from a game snapshot: artificial states, used only to see the pictures. Coverage was not measured. No server is left running. No new toolkit issue; NES-MAP-1 workaround used again.
