# Commentary uncertainties

These were investigated as far as static reading, the existing captures and some helper runs allow. The source uses tentative wording for them.

## Object identity
- Side view: type 39 stuns a standing player and sets life to 200 (confirmed with a control run). What the small white object is stays unknown.
- Side view: the long flat fish of scene $3A (placed as type 4, runs as type 2) has only been seen as a rendered sprite, not in play.
- Parts of the final boss are named after sprite shapes only. The target of the last sniper mission is drawn as a dome on a large machine and is not identified.
- Maze: names for guard, agent, sword guard and machine gunner come from their sprites. Types 7-9 and 11-13 have no sprite; their role as attackers outside the view follows from the turn table and the damage code.
- Maze items: ammunition, medicine, goggles, key and rifle are confirmed by their effects in the helper; the document is drawn as a green book. That the $2C room hands over the key is inferred from the flag set on the way there and was not tested.
- In the maze, bit 6 of the object type has no known use; bit 7 is visibility.

## Leftovers
- The timed captions and the digit display in bank 1 are disabled. The text is probably Japanese; the counter follows bit 2 of controller port 1 (the Famicom microphone).
- The dialogue palette fade in bank 3 cannot be reached. The shootable-flag helper and the no-gravity helper in bank 4, the sprite helper in bank 5 and three helpers in bank 7 ($C209, $C481, $D327) have no callers.
- The text code for characters below $40 (3:8920, 3:9342) has no visible effect, and the texts do not use it.
- VRAM job 3 of the maze engine has no requester.
- Three runs in bank 2 ($9087, $9133, $ACD8) equal bank 6 at the same addresses and have no reader.
- 4:80A3 nearly matches the maze restart table; that it is an older version is a guess.
- Unread table parts: 0:833D and 0:83A3 (64 bytes each) are screen lists of a road with trees, the first under the sky of helicopter scenes $09 and $1B. 2:95B8 (128 bytes) is an underwater panorama with blank parts. 4:BCF8 (4 bytes) is a sprite entry. No record selects them. That they are remains of replaced content is a guess (lead L-024).
- idle_loop_flag, message_line_state, act_card_index and the maze variable leave_kind are written but not read by their engine.

## Behaviour that looks like a mistake in the game
Checked by reading; "helper" means also seen in the helper interpreter from a patched state.
- Two sprite copy loops in bank 7 ($F508, $F595) leave after one sprite because the branch is inverted.
- 7:FA8E: after a hit, the shot's sprite offset overwrites the loop counter. The loop runs on over page $03 and shortens the flash and its protection from 15 to about 10 frames (lead L-023, helper).
- 7:EA61: pressing A during a stun starts an attack with whatever X holds, normally $20. The stun ends at once and the next attack has to wait $E0 frames (helper).
- 7:C355: the X addition of a sprite takes over the carry of the Y addition, so sprites with a negative Y offset land one pixel further right.
- 7:FADA hides the sprites at $5C and $60 for shot B whatever the state of the shot; 7:FB00 tests only two of the four bullets; the search at 7:E693 has no working end test.
- 6:81AA: SpawnTorpedo, SpawnDeltaJet and SpawnSubmarine can leave an empty object record behind. The fighter jet (type 12) is not affected.
- The maze weapon code loops "over all objects" but starts from the button value, so it checks only the first object record.
- 4:AABE clears the sideways scroll twice and never the height (helper).
- 1:A6B5 stores a random pause that is overwritten at once.
- 4:B298 advances its counter twice per frame, so this stage is shorter than the compared value suggests (helper).

## Meaning not settled
- RightEdgeCoverSprites (bank 7): a sprite column at X $F8 that probably hides the column being redrawn; the purpose is inferred from its position.
- Meeting scenes: scenes $27, $28, $34, $35 and $4B cannot be reached through any known path. No exit zone, first-person exit, maze record, restart list, level select entry or fixed exit leads to $27, $34 or $4B; $28 and $35 are entered only from $27 and $34. The meeting scenes have one screen, but their exit zone is at column $FD. That they are leftovers is a guess (lead L-025).
- Some CHR page names (BuildingTilesOne to BuildingTilesFour, IndoorTilesOne and Two, SceneryTilesOne and Two) describe the look of the tiles, not a confirmed place.
- Sound names follow the place where a sound is requested; they were not compared by ear.
