# Commentary uncertainties

`bank:address` is the CPU address. Nothing here blocks reading.

## Settled since round 1
The 13 structural questions of round 1 (analysis/round-1/commentary/uncertainties.md) are answered: see analysis/redirect/r1/findings.json for the evidence and analysis/round-2-disassembly-handoff.md for the regions changed. What stays in the game as it is:
- 4:8885 AreaMapCells and 4:9B5E FloorOpenPath are read past their end without harm. Read in the code, not watched in play.
- 6:B332 AreaStartPositions has no entry for area 10, which reads the next byte.
- FullScreens entries 4 and 5, object type $41 and the regions named Unlisted, Unread or Unused have no user that was found.

## Code without a found caller
18 fragments, among them 0:8088, 0:8242, 3:A3FB, 4:A6E0, 7:C41C, 7:C936, 7:DA27, 7:DD1F, 1:A134, 1:A13D, 1:A7CA, 1:A7FD, 1:B727. They are valid code. Whether they can be reached is open; they are not claimed to be dead.

## Not settled by reading
- titleChoice ($20), and the bits STATUS_UNUSED and ALERT_ROOM_FILLED, are written, but no reader was found.
- Slips in the original, as far as the code shows: 4:867A compares the area where the room is meant; 7:E63C branches into the middle of LimitWeaponAmmo; 6:BB3E stores to objWork3 without ",x".
- 4:8F3F: the branch for objWork4 <> 0 (sound without explosion) seems unused.
- Sound numbers $01-$04, $7C and a few music numbers have no found caller. Sounds are named after the event that plays them; none was listened to.
- Object names come from behaviour, messages and data; only a few looks were checked in decoded tiles.
- AREA_ names are descriptions. AREA_BASE_ANNEX (area 5) says only that it is reached from the base.
- The bank-to-area assignment of pattern tables comes from AreaChrBankPairs; single tiles are not catalogued.
- Metal Gear being hit only from below comes from one artificial start (redirect round 1).
- What a few objects show is open: type $07 (sliding block), $14 (breakable panel), $19 (outlet, gas or steam), $2C (small grey body); the look of types $33 and $34 was not checked.
- 7:E7CC OpenFirstDoor opens only the first door in the list of the room, since TryOpenDoor returns after one door. Read in the code, not watched in play.
- 1:9F3C: the test of objWork3 looks like "every second time", but the counter is set again before each blast, so it never skips.
- 4:9409: only a blast under water raises the alarm. The code is clear; whether that was intended is not known.

## Labels that say something else
These equal the map labels, which this phase does not change. The comments say what the code or data really is (lead r4-scene-label-names).
- 6:9AF9 BriefingHelicopterScene: builds the picture of Snake with a knife; no helicopter. Possible name: BriefingSnakeScene.
- 6:9FF0 Screen_BriefingHelicopter: the screen of that picture. Possible name: Screen_BriefingSnake.
- 6:9A31 Str_BriefingSign: redraws his right forearm lower down. Possible name: Str_BriefingArmLowered.
- 6:9B38 BriefingClearSign: one attribute byte for a blank area below the arm. Possible name: BriefingClearArmColour.
- 6:9A75 BriefingDeparture: last wait of that picture, then the arm moves. Possible name: BriefingSnakeArmMoves.
- bank 0 SoundRotor_*: sound repeated every 52 frames under that picture. Possible name: SoundSnakePicture_*.
- banks 0 and 7 SoundDeparture_*: sound when the arm moves. Possible name: SoundSnakeArm_*.
- 6:B7C1 Str_WhiteFadeA, B, C: three palettes that end in black. Possible name: Str_DarkFadeA, B, C.
- 3:BCB1 EndingBeginPortrait: starts the fade that takes the two portraits away. Possible name: EndingBeginPortraitFade.
- 3:BCC5 EndingShowPortrait: runs that fade. Possible name: EndingRunPortraitFade.
- 3:BFDE Str_EndingPresentedBy: the word STAFF. Possible name: Str_EndingStaffWord.
- 3:BFAB Str_EndingFarewell: PRESENTED BY. Possible name: Str_EndingPresentedBy.
- 3:BF40 Str_StaffHeader: SPECIAL THANKS, KONAMI, SPC TEAM. Possible name: Str_SpecialThanks.
- 3:BE0E EndingStaffHeader: writes that text. Possible name: EndingSpecialThanks.
