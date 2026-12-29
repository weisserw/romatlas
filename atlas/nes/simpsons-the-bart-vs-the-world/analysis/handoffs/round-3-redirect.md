# Round 3 redirect handoff

Input: pass-006, 393232 of 393232 bytes classified, 0 unknown. The map, state, ROM and commentary source are unchanged.
Records: analysis/redirect/r3-attempt1/, leads L019 to L021 in analysis/leads.json.

## Recommendation
**Commentary-only corrections: the list below. No further disassembly round is needed.**
No byte changes kind. The finer boundaries (L019, L020) are proven but optional.

## Accuracy sample
Seed 904177, `python3 -B analysis/tools/r3r_sample.py list`. 129 items from all 32 banks: 69 routines, 42 tables, 18 routines with
inner notes. 17 items were also run in the emulator. 13 room descriptions and 2 sprite descriptions were compared with pictures.

| Result | Items |
|---|---|
| Wrong claim | 5 (3.9%): 3 routines, 1 inner note, 1 table. Round 2 had 22%. |
| Wording nit | 7 |
| Room descriptions | 13 of 13 right |
| Sprite descriptions | 2 of 2 wrong (Lisa's eye, the balloon) |

Both sprite errors come from meanings that were never looked at in a picture. Other sprite names of that kind may hide more.
The other blinking eyes were then compared too (outside the sample): Moe, the pie targets and the Burns dialog are all described correctly.

## Corrections (L021)
Wrong, from the sample:
1. **06:8B91 EyelidHandler.** Reversed. Object type 12 is Lisa's open eye. It is always on the map and is taken off for 4 frames after 15 to 31 steps of four frames: she blinks. Rename to EyeHandler or similar. The same words are in 06:9FEC LisaAtWall_Trigger ("her eyelids"), 07:A011 @PlaceLisaEyelids and 07:A02A @RemoveLisaEyelids.
2. **02:8499, note in HollywoodStages_NmiPhase.** The ship moves 15 lines each way, not 16. The step that changes direction only starts the pause.
3. **11:B4EF AnimateFloater.** The object is a balloon. The second sprite is there from the start. It is a black cover with a white line that hides the balloon behind the bottom edge of the picture (line $B3) and later behind the top edge (line $2C). Remove "was not identified" here and in uncertainties.md for the floater; the confetti are small single tiles.
4. **07:AA7B UnpackCreditsLine.** No branch reads a third nibble. The branch that never runs adds 16 more to the second nibble.
5. **RoomNNColumnMetatiles, rooms 0 to 9 and 11 to 22** (for rooms 1, 14, 15 and 16 the "Rest" part). The last two bytes are not metatile numbers. They are the length word of the screen map that follows: width * height + 4. The note at 1E:C0A5 in LoadRoom must say that all three tables start with a length word that counts itself, that the first has two more bytes ($10 $0F) after it, and that the code adds 2 to step over the third one without reading it.

Wrong, found next to them:

6. **11:B4C9, B4CD, B4D1** (GameOverSpriteX, GameOverSpriteY, GameOverFrames). These are not "floating sprites". They are four fixed sprites in slots 0 to 3: the party hats of Smithers and Burns and their eyes.
7. **16:99EA AnimScript83.** "$FF ends it" is wrong. After the $FF comes the tail address $9833. Its two bytes are also the first two bytes of script 43 at 16:99EF.

Optional wording:
- 17:B02D ClimbMode: 8 of every 9 frames move a pixel.
- 03:AFA6 PlaceWalker: "house rooms" includes the graveyard.
- 15:B8F8 song 12: 3.5 seconds.
- 17:B2E5 SlowDown: from exactly $90, Z is set only on the next call.
- 01:A73A TestWallGrip: Up must be the only button newly pressed.
- 1B:ADC6 room 17: it also has open ground above the tunnels.
- 00:8466 EgyptStages_Main: its call of HideValleyMapSign has no effect, because A is 0 there. The call in EgyptStages_Init works.
- 10:9998 DoorPatchHigh holds a low byte; the name misleads.
- 07:ABAC TitleMenu_Init and uncertainties.md: the continue screen is not reachable (below).

## Mixed add and subtract places
The commentary phase did not save its list, so the 14 places cannot be named one by one. A wider search (`r3r_mixed.py`) gives 29
places, more than its 23. All 29 were read: no wrong comment. The doubtful one, 04:83CF, was also tested in the emulator and is right.

## Finer boundaries (L019): verified, all optional
| Now | Exact split | Is the present description wrong? |
|---|---|---|
| 10:9932 (19), 9945 (2) | 9932 (2) pointer, 9934 (19) patch | No. The cut at 9945 falls inside the patch, but the text says so. |
| 10:9996 (2), 9998 (1), 9999 (15) | 9996 (4) two pointers, 999A (7) open door, 99A1 (7) closed door | No. The cuts fall inside a pointer, but the text says so. |
| 16:993C (18) | 993C (9) script 31, 9945 (9) tail of scripts 21 to 26 | No, only coarser. |
| 16:9955 (16) | 9955 (7) scripts 84 and 85, 995C (9) tail of scripts 27 to 31 | No, only coarser. |

If a disassembly round is ever opened for another reason, apply these and move the start of each ScreenMap two bytes earlier (L020).

## Continue screen: not reachable
- State 17 shows it only when ContinuesLeft is not 0. Only START sets ContinuesLeft (to 2).
- State 17 is requested in two places. One is Start on the logo or credits (07:B16B, TestStartButton), and state 15 has cleared ContinuesLeft by then. The other is Select in the PRACTICE menu (11:AE5D, WorldMap_NmiPhase), and PRACTICE can only be chosen while ContinuesLeft is 0.
- Emulator: after START and a game over with the lives patched to 0, ContinuesLeft is 2, state 15 clears it, and the menu shows START and PRACTICE.
- Forced by a RAM write, the screen works: CONTINUE, END GAME, "2"; CONTINUE leads to the map with 1 left.

This is a static argument plus one test route, not a proof over every possible input.

## Milestones
Two scenes were added (game over after START, forced continue screen). All others in scenarios.json are visited. Nothing practical is
left. A boss or a whole world by pad input only was not tried: it needs every earlier stage and would not change the map.

## Rejection review
There is no unknown range. L003, L005, L009 and L014 were not reopened; no new evidence was found for them.

## Not checked
- About 40 of the 63 comments that give a number of frames, steps or lines were listed but not read again.
- Sprite names in general were not compared with pictures; only the two in the sample and three groups of eyes were.
- The credits, column table and game over table corrections were not run in the emulator; the first two follow from the code and data, the third from a picture.

## Notes
- The r3r_ tools need analysis/scratch/r1b/game.lst (deleted): copy commentary/source/game.asm and image.nes there and run ca65 with `-l game.lst`.
- Toolkit: no new issues.
