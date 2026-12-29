# Round 2 redirect handoff

Input: pass-005, 393232 of 393232 bytes classified, 0 unknown. The map, state and commentary source are unchanged.
Records: analysis/leads.json (L016, L017), analysis/scenarios.json, analysis/redirect/r2-attempt1/.

## Recommendation
1. One short disassembly round for L016 (table boundaries only; no byte changes kind, so the total stays 393232 of 393232).
2. Then a commentary round for L017. The list below is not complete: 17 of 78 sampled items (22%) had a wrong statement, so the
   hand-written claims outside the sample need checking too.

No reason was found to change Code or Data anywhere. No other lead is ready.

## L016: ready batch for disassembly
Run `python3 -B analysis/tools/rr_bounds.py` first; it prints the bytes behind each row.

| Range | Map now | Change to | Evidence |
|---|---|---|---|
| 16:93BE-94E2 | 167, 26 and 100 bytes | SpawnXLo 93BE-947E (193); correction table 947F-94E2 (100) | Its three sister tables have 193 entries. Rows $A7-$C0 read 9465-947E, 26 of 26 in the emulator. 9465 and 947F are not low/high tables: they are two base operands, for house rooms (rows $37-$7D read 949C-94E2) and ship rooms (rows 0-$36). |
| 08:8EDE-8F10 | 51 bytes | 14 high bytes 8EDE-8EEB; scripts at 8EEC, 8EF3, 8EFA, 8F01, 8F08, 8F0D | Low/high spacing is 14. The last script ends on the $FF at 8F11, which is also byte 0 of SquirtPrizes. |
| 04:8BDE-8C0F | 50 bytes | 7 high bytes 8BDE-8BE4; scripts 8BE5, 8BEC, 8BF3, and pointer target 8BF8 inside script 2; frame lists 8C01 and 8C09 | Spacing 7. Script 3 starts on script 2's tail pointer, and the emulator loads it that way. |
| 06:9C88-9CB1 | 20 and 22 bytes | 8 pointers 9C88-9C97; height pairs 9C98-9CB1 | The lowest pointer target is 9C98. |
| 07:B1E5-B208 | 7 and 29 bytes | lengths B1E5-B1E8; pointer high B1E9-B1EC; pointer low B1ED-B1F0; line numbers B1F1-B208 | Operands B1E4, B1E8 and B1EC with X = 1 to 4. |
| 09:B932-B93D | 2 and 10 bytes | one table: 3 records of 4 CHR banks | 09:A650 indexes by StageEntry*4. |
| 08:9ECA-9EDE | 17 and 4 bytes | GapCoverFrames 9ECA-9EDB (18); GapCoverY 9EDC-9EDE (3, operand 9EDB is table-1) | Four sister tables have 18 entries. |

## L017: corrections for commentary
Routines:
- FreezeSerpent, ThawSerpent (01:AE04) and the HomerScene comment: the bit does not stop the serpent. It then flies down and right at heading $60, speed $60, until it is removed.
- LockScrollBelow (02:8794): reversed. The flag is set before line A; entry 8797 sets it at or past A. The name misleads too.
- AirPocketHandler (04:8CBF): five sizes (0 hidden; 1-3, 4-7, 8-15, 16-23, 24), not four.
- BlinkPalette (1F:F487): not a toggle. Bit 1 is set when counter AND A is 0, otherwise cleared.
- BoxFromCaller (1F:EF47): a second use in one record takes slot 0, not Y.
- BossNorthPoleHollywood_NmiPhase (09:A9AF): SelectBossChr picks the sprite bank, not background tiles.
- EpisodeDialog_Init (10:83BF) is game state 1, not 4. IntroShow_Init is state 0, not 1. State 4 is the stage tally.
- MapCollisionPair (1E:DDB7): layout 1 uses pair 0, but entry 2 (Sphinx) uses pair 2.
- BuildLeftTileColumn (1E:C900): 30 tiles, not 29.
- DrawCard (11:A2DB): the palette comes from bits 0-1 of the patch header byte.
- SweepBoxes (1E:DEDA): takes the first match in list order, not the highest. 109 of 605 lists are not sorted by row.
- SetSpriteChrSet (1E:D3E1) and symbol SpriteChrSet: 4K steps, not 8K.

Tables:
- AnimScript0-85 (60 comments, bank 16): left and right world X limits (words), optional frames, $FF, then a tail address or $FF. Scripts 43-45 start with a frame list pointer.
- MapIconSpriteHeader (10:9713): two CHR banks, first and last free OAM position, then the backdrop colour.
- 17 room parts have the wrong name after a bank split; the map labels are right. 0D:A000 and A2A0 (Room16 ColumnMetatiles rest, ScreenMap); 0F:A000 and B41B (Room15, same); 13:A000, A5BF, BDC9 (Room04 ScreenColumns rest, ColumnMetatiles, ScreenMap); 19:A000 and ABC3 (Room01); 1B:A000 and A963 (Room14); 1D:A011, A0CB, A185, A195, A2D9, AB5C (Room13 MetatileBottomRight rest, MetatileAttributes, BgPalette, ScreenColumns, ColumnMetatiles, ScreenMap).
- Pointer blocks that name a label in the wrong bank pair: 01:BE50 is SphinxSolidRows (05:B8B1); PirateShipPointers is PirateShipSolidRows (16:8000); 03:BF56 and BF60 are GraveyardSolidRows (16:8699); 03:BF6A is HauntedHouseSolidRows (16:8CC3).
- PlayerModeHandlers (17:B013), all minus 1: StandMode, AirborneMode, RunMode, IdleAnimMode, ResetPlayerMotion, IdleAnimMode, ClimbMode, ClimbMode, SkateLandMode, SkateMode, SkatePushMode, SkateJumpMode, SkateFallMode.
- Names and comments of the L016 tables follow the new boundaries.
- Optional: 00:97AC zone 0, 00:97F3 zone 2 and 06:96AA zone 3 have reversed column limits and never fire. Say "no caller found" at 1F:E732, EB1E, F1D4, F240, F26F and 17:B950.

## Milestones
Both open items were done with controller input only, starting from scratch/map1.snap, and replayed to the same end state.
- Junk left by its MAP sign: 2152 frames. Climb the left mast (X=$187) to line $250, go left along the boom. The map moves on to the sliding puzzle. This is LeaveSequence, the normal exit without a tally.
- Bartman cape: 1810 frames. Jump from the boom at line $360 to the cape near X=$30. Song 3, form 1, timer 123 after 40 frames; he then flies.
- Replay: `python3 -B analysis/tools/rr_replay.py junk-exit-inputs` or `cape-inputs`.
- Not tried: a boss or a whole world by input only. It needs every earlier stage; the bosses were beaten before from patched states.

## Notes
- The rr_ tools need analysis/scratch/r1b/game.lst (deleted, 1 minute to make): copy commentary/source/game.asm and image.nes there, then run ca65 with `-l game.lst`. rr_ptrs.py also needs analysis/scratch/r2/c.json, which is redirect/r2-attempt1/consist.json.
- Set NmiLock to 1 before calling a ROM routine from a test, or the frame interrupt overwrites the test values.
- Toolkit: no new issues.
