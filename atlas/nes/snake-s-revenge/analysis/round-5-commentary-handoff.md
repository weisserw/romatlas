# Round 5 commentary handoff

Status: complete, with the final editorial review. Input checkpoint: pass-006. Classification, maps, state.json and ROM unchanged; no game run was made.

- Source: commentary/source, byte-identical on a fresh verify (commentary/verification.json). Reading copy: commentary/reading-after.asm. `commentary.py verify`, `read` and `audit` pass.
- Round 4 commentary: complete copy in analysis/round-4/commentary, compared by hash (53 files) before the original was replaced.
- review.json: 4,257 regions with summary and source lines; editorial_audit is reviewed. Limits: commentary/editorial-audit.md.

## Changes
- 46 labels applied by address, with inner labels. Source names equal the map labels (0 differences).
- 26 constants renamed: the 17 of the disassembly handoff and 9 for sounds, strings and one screen (SND_SNAKE_PICTURE, SND_SNAKE_ARM, STR_BRIEFING_ARM_LOWERED, STR_CABLE_CAR_PALETTE, STR_ENDING_FACIAL_CHANGE, STR_DARK_FADING_A, B, C, SCREEN_BRIEFING_SNAKE).
- Names that exist only in the commentary: FadeByScriptFromBankThree (7:C6AE), BriefingSnakeArmMoves_repeat_sound, and the branch letter_d in PrintIntroText (6:962C).
- Text decoder in families.py: digits, the # of the key card messages, the D of ALL ANGLES AND. 19 decoded texts changed. The 137 texts quoted in the map were compared: the same, except that the map leaves out the gap in ten two-line names.
- 20 hand-written notes corrected: 11 with a wrong number (key card, Metal Gear, operation, ranks), 9 on scenes and pictures. The last credit reads PC TEAM, not SPC TEAM.
- Added: quoted names of weapons and equipment, and what opens each door beside its record.
- analysis/scenarios.json: the card of the Big Boss recipe is card 5. analysis/investigation.md: entry for round 5. gameplay.md had no wrong digit or old name.

## Key cards
Card n is equipment n-1, item n+11 and door condition n-1. Checked in TryOpenDoor (4:94AF: owned and in use), GiveItem and GiveEquipment (7:E42E), PickupMessages (6:92C8), the name table (4:B2EB), IsItemOwned (1:8DE4: the silencer appears only once card 1 is owned) and the door lists. Doors by card 1-8: 44, 54, 36, 28, 14, 12, 17, 3. Other doors: 6 need the area boss beaten, 17 open only by an event, 73 are open to everybody.

## Leads
r4-scene-label-names and r5-digit-names are verified. No lead is open, and no label is known to be misleading.

## Still open
See commentary/uncertainties.md. Mainly: what types $07, $14, $19 and $2C show, 18 code fragments without a found caller, sounds not listened to, 1,743 uniform records reviewed by format only.
