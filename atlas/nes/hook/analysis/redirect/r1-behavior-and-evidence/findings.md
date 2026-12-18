# Findings: r1-behavior-and-evidence (round 1 redirect)

Input checkpoint: pass-001-final. The map, state, commentary and ROM were not edited. Addresses are bank:CPU.
"Unpatched" means controller input from reset and nothing else. Most unpatched stage runs use the game's own title code
(Right Up Up Down Down Right Left Up), after which B walks to any linked map node and A enters it. "Patched" means RAM was set.

## Method and its check

`tools/nes.c` is a small NES simulator written for this attempt (3000-5700 frames/s). It records every opcode fetch, operand
fetch and data read of PRG ROM. It is not a general emulator. Checks against the toolkit emulator, comparing all 2048 bytes of CPU RAM:

| Run | Frames | Bytes different |
|---|---|---|
| menus and play from reset, compared at each checkpoint (cross-check.log) | 2016 | 0 |
| Hook fight won, ending, credits, title (replay-node24-toolkit.log) | 8954 | 0 at each comparison |
| Stage cleared at node 19, back to the map (replay-node19-toolkit.log) | 17286 | 0 at the end |

Search (`go` in tools/lib.py) keeps saved states and extends them with random input. It never writes RAM; every result is an input
log from reset in `inputs/`. Snapshots live in scratch and are rebuilt with prepare.py, allnodes.py, prepare.py.

## A. Classification

Observed coverage (coverage-summary.log, coverage.bin):

| | Before | Now |
|---|---|---|
| Instruction starts fetched, unpatched | 6109 | 16203 of 18763 (86.4%) |
| Instruction starts fetched, patched runs included | 11134 | 17386 (92.7%) |
| Code regions with a fetch, unpatched | - | 449 of 505 |
| Code regions with a fetch only in patched runs | - | 31 |
| Code regions never fetched | 153 | 25 |

1. Every opcode fetch was at an instruction start of the map, and every operand fetch was inside Code.
2. Data reads inside Code come from five places, all explained, none a misread table:
   - 0:8174-8175, DrawStageMarkers overrun (B7);
   - 0:8239-8388, the last flying frame is copied in the NMI after bank 0 was selected (B9);
   - 1:830D, WalkAcceleration index $FF (B8);
   - 3:8553, the rock barrier LDA that should be a JSR (B5);
   - 7:FF8B, read by the INC in the MMC1 reset idiom.
3. Indexed readers (reader-extents.log): reads past a base region are contiguous sub-tables read on purpose, apart from the overruns
   above and one stale frame number (B10).
4. Never fetched (25): seven reset stub copies at banks 0-6 $BF64, seven lone or idle handlers (0:85CE, 1:99E8, 2:9209, 3:8421,
   3:9442, 6:84A0, 6:85CC), SwapLeftRight 1:8ABD, InitPirateFaller 3:943A, PirateClimbDown 3:9800,
   PirateThrow 3:984A, SfxStop 6:8077, OrderTransposeSong 6:83E6, SoundIsActive 6:8686, SequenceJump 6:86E8, IrqHandler 7:E106,
   StopSfxThunk 7:E14E, SoundActiveThunk 7:E1E0. All decode completely with valid branch targets and fit between neighbours.
   Code stands as a static classification; reachability is not claimed. PirateUnreachedChecks 3:95E5 is part of a region that does run; its own
   instructions were never fetched.
5. Noise (noise-check.log): no noise region has a code-like run (at most 4 distinct mnemonics before a return), and no operand refers into one
   except `STA $FC20` at 7:C394. Generic Data is upheld.
6. 4:B320-B347 of UnusedNoise4_00 is read, 40 bytes: it directly follows the Hook's cove map and serves as the row below the map when the
   view is at the bottom. Still not authored data, but "no code refers to it" is too strong.
7. Padding bytes 1:AFAD-AFAE are read once in town stage 9 (B10). Still padding.

### Map correction proposed (one)

UnusedNoise7_12, file 129808-130096 (7:FB00-FC20), joins three different things:

| File | CPU | Bytes | Content |
|---|---|---|---|
| 129808-130063 | 7:FB00-FBFF | 256 | noise, stays generic Data |
| 130064-130095 | 7:FC00-FC1F | 32 | uniform $FF: Padding |
| 130096 | 7:FC20 | 1 | $00: Data, write target of SoftReset |

SoftReset writes A to $FC20. A is always 0 (soft-reset.log, and SelectPrgBank ends with bank >> 4), and the ROM byte there is 0, the only $00 in
an $FF run of 128 bytes. Writing a value equal to the ROM byte avoids a bus conflict, so the byte looks placed. The purpose is an inference; the target and value are observed.

## B. Behavior

1. **Hook fight.** Won unpatched (hits 12 against 16; natural-wins.log, inputs/node24-won.json). 2:A2E6 stores 1 and 2:A2EB then
   stores $78 in ScreenResult, not StageEndDelay (fight-ends.log). The main loop only tests the sign, so messages 20-22, credits and title follow. The visible
   effect is that the scene fades after about 30 frames instead of the usual 120-step delay (about 240 frames).
   Losing (patched hit counter): result $FF, message 13, one life lost, ContinuesLeft = 0, then play goes on with the remaining lives. The fight can be retried.
2. **ShoveActive $03D2, $0478, $0479, $031B, $0706.** No nonzero write in the unpatched flights, fights and 16 platform stages
   (natural-wins.log, natural-platform-sweep.log, 80000 search frames per platform stage). Agrees with the static search.
3. **Pitch envelope carry 6:8627.** Never taken: 9 songs of 12000 frames and 32 effects of 600 frames, about 122000 envelope steps
   (sound-carry.log; the sound requests were patched). The slip has no effect on the shipped music.
4. **Pirates.** 3:95E5 never ran. It holds the only writers of PIRATE_CLIMBS_DOWN and PIRATE_THROWS, so 3:9800 and 3:984A cannot start either.
   PirateStagger compares ObjVariant with $19 and $1B. Those are the placement *type* numbers of InitPirateFaller and InitPirateJumper, the two pirates that
   leave edges, so the test looks at the wrong variable. Neither type is in any of the 16 placement lists or created by code.
5. **Claimed slips tested with patched positions** (bug-tests.log):
   - Rock barrier 3:9EA0: PlayerVelX becomes -3 with the player on either side. Confirmed.
   - ProbeSwimTiles: a current only under the third probe leaves the velocity as without current; under the first or second it changes by $17. Nodes 3, 8, 19. Confirmed.
   - UpdateRollingBall 3:9B61: writes $054B (slot 0) from slot 7; the ball falls in whole pixels. Confirmed.
   - DrawObjectSpriteWideCull, called artificially: releases objects 40 pixels outside the left or top edge and keeps those at 120. Confirmed reversed.
   - Not tested at runtime: the SfxStart noise test at 6:804C (static only).
6. **Creatures**, from rendered sprites and their stages (creature-*.png, acorn.png): $27/$28 is a small round body with several short legs that crawls over
   cave walls, more like a spider than a crab. $45/$46 is an acorn with a checkered cap that drops and rolls. $47/$48 is a white-bodied flying insect with red head
   and no stripes; "bee" stays a guess.
7. **New: DrawStageMarkers 0:8105 starts at X = $1B**, the 28th flag of 27. For player 2 that byte is $03A1 SfxRequest, here $FF. The marker address then comes from the code
   bytes $20 $F0 at 0:8174, and tile $A8 lands at name table $2020. Seen in an unpatched two-player run (stage-marker.log). The column is hidden by the left mask. For player 1 the byte is player 2's flag for node 0.
8. **New: class $FF indexes WalkAcceleration far past its 26 entries.** Class $FF is the inside of solid ground and also snow floor of stages 13 and 14.
   The byte read is 1:830D = $C9, inside UpdatePlayer. Speed goes to $00C9 and $0100 in two frames, instead of $10 per frame (walk-acceleration.log; patched position, and the same read happens in unpatched play).
   A port must keep this value.
9. **New: one late upload after a flight.** In the won flights at nodes 7 and 18 the last queued flying frame is copied by the NMI after the main loop selected bank 0, so 84 code bytes
   go to the name table (late-upload.log). The captured frames show a uniform picture, so nothing is visible. Harmless.
10. **New: InitFlame 3:B1E1 does not set ObjFrame.** A reused slot keeps the old frame number for the first drawing. With value 6 the six-entry table TownSprites1x1 is overrun and
    padding is drawn as a tile for one frame. Seen in unpatched play at node 22. The six-entry table extent is correct. That the object was a flame is inferred from slot contents and code, not traced to its creation.
11. **Tile classes** 13, 17, 19, 20, 22, 23 and 25 occur in no stage map and no class table (tile-classes.log). So conveyors, the control-swap tile and the ice class 17 cannot occur in the shipped stages.
12. **Town sway.** Stages 9 and 10 have masts, rigging, gun ports and cannons and are named "hook's ship" (town-sway-stage9.png). The camera moves 4 pixels each way in X and up to 2 in Y over 64 frames while the player stands. This is best read as a ship rolling; intent is an inference.
13. **Soft reset.** Pad 2 holding exactly Select, Start and Left restarts the game, unpatched. Three other combinations did not.
14. **Stage completion** (stage-exit.log, patched; node 19, unpatched): dust and marbles are counted into the bonus (50 each: 4 + 3 gave 350), 30 health is added, result 1.

## C. Milestones

| Milestone | Result |
|---|---|
| Stage cleared by play | Yes, unpatched: node 19, Hook's cove, 8 of 8 pearls and the tooth, exit sequence, marker on the map. Reached with the title code |
| All 7 flights, Rufio fight (3:14), Hook fight (12:16), ending, credits, title | Yes, unpatched, each from its own title-code run |
| Player 2 turn | Yes, unpatched; pad 2 alone controls it, then play returns to player 1 |
| High-score name entry | Reached with patched score and lives; initials TNK entered with real input, table and later screens correct |
| All 25 linked nodes | Entered unpatched with the title code |
| On-foot platform stage cleared by play | No. Best: pirate forest 3 of 4 items from a normal new game; ghost mine 4 of 5 items |
| Whole game in one run without the title code | Not attempted |

## Limits

- The simulator has a scanline PPU and no audio output. Agreement with the toolkit was checked on the runs above only.
- 71 data regions were never read in any run (reader-extents.log), mostly frames, sounds and messages of scenes not reached. Their roles rest on static evidence.
