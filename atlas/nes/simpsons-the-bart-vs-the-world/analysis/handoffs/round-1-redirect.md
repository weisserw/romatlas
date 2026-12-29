# Round 1 redirect handoff

Input: pass-004, 393225 of 393232 bytes classified, 7 unknown. The map, state and commentary source are unchanged.
Records: analysis/leads.json, analysis/scenarios.json, analysis/redirect/r1-attempt1/.

## Recommendation
Run another disassembly round, then commentary. The batch below settles the last 7 bytes and corrects table boundaries and labels.
After that, no further redirect lead is known.

## Ready batch for disassembly
| Lead | Ranges | Change |
|---|---|---|
| L010 | 00:9661, 04:936A, 06:902D, 07:AE0A, 08:84D6, 09:A7E8, 1F:E66E | Unknown to Code: unused RTS. Decide each byte separately. Static inference, no caller, not executed. 08:84D6 is the weakest case. |
| L011 | 14:851B-8550, 1E:D05A-D08F, 17:A7AF-A802, 14:9137-91B5, 02:89B0-89E3, 03:B663-B686, 00:8C75-8CF6, 07:A332-A337 | Split at the boundaries given in the lead. Kind stays Data. |
| L012 | 16:9E03-9E0B, 08:84F3-84F5, 08:9551-9553, 09:A85F-A862 | Record the reader. The operand is table-1. |
| L013 | 10 fixed labels and the metatile labels of every room | Rename only. |

Run `python3 -B analysis/tools/r1_check.py` first; it checks the bytes behind L010 to L012.

## Corrections for commentary
- AbandonStage and AbandonSequence (1F:ECBB) are the normal stage exit. Change the names and every comment that says the sign abandons the stage.
- HideRoomOneExtra and SetUpEntryOne (Egypt) hide and show the MAP sign of the Valley of the Kings, not a collectable.
- Title menu: START is left (MenuChoice $20) and PRACTICE is right (0). The bonus menu is PRACTICE and is not hidden.
- HiddenNames_Trigger (08:9489) counts ten jumps in one place, not pushes against something.
- Write these operands as table-1: `StartFilmSetObjects_Done,y` (08:82AF), `@Done,y` (08:953A, 16:9DFC, 16:9A98), `@NoButton,x`, `@FloeKept,y`, `UnusedResetMotion_Done,x`, `IsObjectNear_Done,y`, `@Done,x` (07:B1C9).
- 08:84F3 and 16:9E03 have readers. UnusedSolidTail (07:A334) is read by the page 4 list. WallBlockScript (00:8C75) is five scripts.
- Update the comments at 02:89B0, 17:A7AF, 14:851B, 1E:D05A and 03:B663 to the L011 boundaries.
- uncertainties.md: the fourth word of a state descriptor repeats the Main routine; it does not point to a spare RTS. Rooms 16, 17 and 20 have no selector. The junk wall has now been tried in the emulator.

## Milestones
- Now visited, artificial state: four boss defeats with tally, both complete endings, pie game from the ending, Bartman flight, exits of all stage types including the valley sign (its alive bit was set by hand), Soundstage 3 names, controller 2.
- Now visited with controller input only: PRACTICE menu and the hidden dedication.
- Not visited: a full playthrough by input alone, winning a stage or boss by input alone, picking up the Bartman cape in play.

## Closed or deferred
- L014: tables without a reader. Rejected after direct, base-1, immediate and pointer searches; none looks like code.
- L003, L009: uncalled routines. No caller found; they stay code. Reopen with a new reference.
- L005: the MMC1 overlays are never selected; all callers were listed.
- Opcode coverage of the new scenes was not collected. Tracing is about 14 times slower (toolkit issue NES-002) and none of the ready leads needs it.

## Resume
Emulator scripts are in analysis/tools: rdx_exits.py, rdx_exits2.py, rdx_boss.py, rdx_end.py, rdx_feat.py, rdx_valley.py. My snapshots were
deleted. A snapshot r1_sX_Y is state X, entry Y after req(X, Y, world) and 90 frames. rdx_exits.py makes most of
them and must run before rdx_exits2.py and rdx_feat.py; make 8/0, 7/5 and 6/0 by hand if a script asks for them. Run `rdx_boss.py pilot`
before rdx_end.py. srcaddr.py needs a ca65 listing at
analysis/scratch/r1b/game.lst.
