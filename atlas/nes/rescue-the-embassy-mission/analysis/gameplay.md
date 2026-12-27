# Gameplay research

Game identified from ROM text and frames: KEMCO logo, "RESCUE" title, ranks LIEUTENANT/CAPTAIN/COMMANDER, missions TRAINING/TARGET/ULTIMATUM/TRIGGER/JUPITER (bank 2 $8161-$81B9).

## Published facts (sources)

- English NES title with punctuation: **Rescue: The Embassy Mission** (https://en.wikipedia.org/wiki/Hostages_(video_game), VGCollect https://vgcollect.com/item/5665). NES port of Infogrames' Hostages, published by Kemco (Kemco-Seika).
- US NES release year: **1990** (January 1990 per VGCollect https://vgcollect.com/item/5665; "NA 01/??/1990" per https://www.honestgamers.com/3869/nes/rescue-the-embassy-mission/game.html; both read as search-result extracts). The manual carries a 1989 KEMCO copyright, and Japan was December 1989, which explains sources that say 1989.
- Genre: tactical shooter (Wikipedia). Other databases say action, strategy or shooter.
- Distinctive feature: three linked phases with different views: sneaking snipers past searchlights (side view), sniper scope and rappelling onto the facade, then a first-person room search. Results are presented in a newspaper-like report whose tone depends on performance (Wikipedia; report screen confirmed locally).

## Manual facts

Source: USA manual scan, https://archive.org/download/NESManuals/Rescue%20-%20The%20Embassy%20Mission%20%28USA%29_text.pdf (also controls page https://almarsguides.com/retro/walkthroughs/nes/games/rescuetheembassymission/misc/controls/).

- START leaves the demo. Rank raises searchlight count and enemy speed. Mission time limits: Training 18, Target 16, Ultimatum 14, Trigger 12, Jupiter 10 minutes. The time limits are confirmed locally as the digit table at $C679 (bank 7). The searchlight sets hold 14 lights for Lieutenant, 18 for Captain and 16 for Commander (4:$A638, $A6EE, $A68D), so the number does not rise with every rank.
- Training has no captives. At least one sniper must reach a marked spot.
- Snipers Mike, Steve, Jumbo: left/right run, up enters doorway or jumps wall, down goes prone, down+direction somersaults, A or B in a hiding spot shows the map.
- Rescue team Ron, Dick, Kemco. SELECT returns to the command map, A selects/fires, B cancels.

## Confirmed locally

See scenarios.json. RAM contract used for shortcuts: $042F rank, $0430 mission, $0436-$0438 sniper result ($FF lost), $0439 current sniper, $0442 bit0 shot / bit4 reached goal, $0470+16*n rescue-team records (+1 state: 0 roof, 1 rappelling, 2 inside, $FF lost; +8 climb action), $04A0-$04CF interior actors ($C0+ = gone), $0420 bit5 time over, $E5/$E7/$E9 bit 7 = a hostage was lost (2:$81BA; any lost hostage, sniper or rescuer prevents TOTAL VICTORY).
Ending reports by $7F and squad flags (2:$839A): none lost = TOTAL VICTORY, a rescuer lost = DIFFICULT MISSION, otherwise DISASTER. All three snipers shot = GAME OVER (seen in unpatched play).
Game Genie code KAAAAI ("characters enter doors super quick", https://almarsguides.com/retro/walkthroughs/nes/games/RescueTheEmbassyMission/GameGenie/) was not tested.

### Added in redirect r1-a1

Runs marked natural were found by a script that reads RAM and backs up with snapshots, then saved as plain button lists. No RAM is written; see scenarios.json SC-05, SC-09, SC-17 to SC-21.

- Sniper N must enter his own post (doorway ids 4, 6 and 11). His post number is the count of snipers already placed, so a lost sniper frees his post for the next one.
- Window entry: stop level with a floor, wait until no silhouette is in that window, then A+right. A silhouette knocks the rescuer off the rope. Sliding must be braked with up after 8 to 23 frames.
- Indoors: up walks, left/right/down turn, holding A aims and fires. A killed enemy is removed when his falling animation ends, or earlier if the player leaves the view. A hostage counts as freed only after leaving the view. Leaving also resets the shots taken. (Corrected in the final audit from 6:$ACE9, $9293; this line used to say that kills count only after leaving.)
- Enemy shots in one encounter that lose the rescuer (6:$9168): 4, 4, 3, 2, 2 for Training to Jupiter; the last of them is fatal. Frames with the crosshair on an enemy needed to kill him (6:$AB15): 3, 4, 4, 4, 5. Starting enemies: 16, 19, 29, 36, 40.
- Clearing the building ends the mission at once: Training shows GAME CLEAR only; Target and Jupiter continue to the report. TOTAL VICTORY was reached by play in both.
