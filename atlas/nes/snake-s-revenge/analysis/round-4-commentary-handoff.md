# Round 4 commentary handoff

Status: complete, with the final editorial review. Input checkpoint: pass-004. Classification, maps, state.json and ROM unchanged; no game run was made.

- Source: commentary/source, byte-identical on a fresh verify (commentary/verification.json). Reading copy: commentary/reading-after.asm. `commentary.py verify`, `read` and `audit` pass.
- Round 3 commentary: complete copy in analysis/round-3/commentary, compared by hash (53 files) before the original was replaced.
- review.json: 4,257 regions with summary and source lines; editorial_audit is reviewed. Limits: commentary/editorial-audit.md.

## Leads
- r4-label-names is applied and verified, including inner labels and comments. Source names equal the map labels (0 differences).
- 4:A476 and 4:AF99 name the letters: B (tile $22) at $2464, A (tile $21) at $24C4, line ends $17 at $24C1 and $18 at $24DE.
- New, low priority: r4-scene-label-names, see below.

## Second reading
150 comments drawn at random (banks 0-7: 8, 50, 7, 15, 35, 8, 14, 13) from 1,937 that a word search found to make a claim. Each was tested against the instructions, with callers, tables and timers where needed.

Two were wrong, both fixed:
- 6:AEA5 RunDemolition: only the first door in the list of the room opens, not all doors.
- 4:A482 WeaponPageRowOne: the last two steps draw one weapon each, not two.

The first is in the summary of a long scene. That group was therefore read again as a whole: cut scenes and gameplay states, doors, colours and fades, descriptions of pictures, elevators, texts on the screen. 37 more comments were corrected or made more exact, one pattern table note and five constant names. The main cases:
- The briefing picture with a "helicopter and sign" is Solid Snake with a knife; the string redraws his forearm.
- Fades described as going to white go to black.
- Ending texts were paraphrased wrongly (STAFF, PRESENTED BY, SPECIAL THANKS, Turner, Myer, world peace day).
- The transceiver page says TRANSMIT and DETECT, not RECEIVE.
- The two strings after Metal Gear is destroyed redraw it as a wreck; they are not text.
- 3:A017 gives points for one step of rank at most.

The sample rate (2 of 150) understates this group: many sampled claims are simple, and mistakes gather in summaries and in descriptions of what is seen.

## Labels that say something else
They equal the map and were not changed; the comments give the real meaning. The names in the last column are proposals.

| Place | Label | What it is | Possible name |
|---|---|---|---|
| 6:9AF9 | BriefingHelicopterScene | builds the picture of Snake with a knife; no helicopter | BriefingSnakeScene |
| 6:9FF0 | Screen_BriefingHelicopter | the screen of that picture | Screen_BriefingSnake |
| 6:9A31 | Str_BriefingSign | redraws his right forearm lower down | Str_BriefingArmLowered |
| 6:9B38 | BriefingClearSign | one attribute byte for a blank area below the arm | BriefingClearArmColour |
| 6:9A75 | BriefingDeparture | last wait of that picture, then the arm moves | BriefingSnakeArmMoves |
| bank 0 | SoundRotor_* | sound repeated every 52 frames under that picture | SoundSnakePicture_* |
| banks 0 and 7 | SoundDeparture_* | sound when the arm moves | SoundSnakeArm_* |
| 6:B7C1 | Str_WhiteFadeA, B, C | three palettes that end in black | Str_DarkFadeA, B, C |
| 3:BCB1 | EndingBeginPortrait | starts the fade that takes the two portraits away | EndingBeginPortraitFade |
| 3:BCC5 | EndingShowPortrait | runs that fade | EndingRunPortraitFade |
| 3:BFDE | Str_EndingPresentedBy | the word STAFF | Str_EndingStaffWord |
| 3:BFAB | Str_EndingFarewell | PRESENTED BY | Str_EndingPresentedBy |
| 3:BF40 | Str_StaffHeader | SPECIAL THANKS, KONAMI, SPC TEAM | Str_SpecialThanks |
| 3:BE0E | EndingStaffHeader | writes that text | EndingSpecialThanks |

## Still open
See commentary/uncertainties.md. Mainly: what types $07, $14, $19 and $2C show, 18 code fragments without a found caller, sounds not listened to, 1,778 uniform records reviewed by format only.
