# Round 2 redirect handoff (attempt r2-a1) - FINISHED

## Checkpoint
- Input: pass-003 (maps/current.json == maps/pass-003.json, sha256 38ea1bdfe1f6e41d028f48ec3242c47f8c4a284c064c08853f8801ea025e2604),
  262156 / 262160 bytes classified. Unknown: bank 13 file 0x1b628-0x1b62a (CPU $B618-$B61A), bank 14 file 0x1c16c (CPU $C15C).
- ROM, map, state.json, commentary and the configured binary were not changed. Research only: analysis/redirect/r2-a1/.
- Proposed this pass: 4 B Code (L012). Accepted: none yet (disassembly review needed).

## Ready leads
1. **L012** (low priority, 4 B): classify $B618-$B61A (`86 0F 60`) and $C15C (`A8`) as Code, Static, reachability unknown.
   - $B618: exact gap after Player_FireSpecial's `jmp Shot_SpawnPattern`, before Shot_SpawnPattern. `stx $0F; rts` stores the
     shot-slot cursor ScriptPtr exactly like Shot_Spawn's only exit ($B6C4, the only other `stx $0F`); a jsr->jmp edit of
     `jsr Shot_SpawnPattern; stx $0F; rts` leaves exactly these bytes.
   - $C15C: exact gap between PixelToNtAddr's rts and NtAddr_Step. NtAddr_Step's only input is Y. `tay` + the table/jmp() body
     matches the idiom in 6 of the 13 jmp-indirect dispatchers. LoadPalette (`tay`) / LoadPaletteY sets the precedent for a
     separate A entry and Y entry.
   - Recipe: run `python3 analysis/redirect/r2-a1/tools/l012_check.py`. It should find no trace coverage on the 4 bytes and only
     `lda $B600,y` operands in bank 15, which read bank 11. Then review analysis/redirect/r2-a1/notes.md Item 1. If accepted,
     map.annotate 0x1b628 len 3 and 0x1c16c len 1 as Code Static (low confidence) with "no caller known" comments. Do not mark them
     Observed or dead. If rejected, keep them Unknown and record which constraint failed.
2. **L013** (low, 0 B): commentary fix. The "no reader found" blocks are length-prefixed PPU blocks passed to PpuBuf_AppendBlock:
   $D2DE (43 B) by MS0E_EndingInit and $D4C9 (22 B) by MS1F_TextScreen. Their length bytes $2A and $15 match the region sizes exactly.
   Also add the gameplay facts below to the commentary (castle sub-stages, the $8B warp, MainState $1A ending, and that the
   area-end text needs A then B).

## L005 gameplay outcome: ending reached (artificial)
All runs used a CPU-RAM survival patch, written every 6 frames: $4D=$1F, $50=$80, $51=3.
- The MainState $0C area-end text hang was caused by the test input. The scene needs alternating A and B presses. A only, B only,
  A+Start and no input all hang.
- AreaIndex 9-13 are Dark Castle sub-stages (displayed as area 9). Area_Advance sends indexes >= 9 to MainState $0D.
- Stone rooms are warps. Object type $8B (bank 3 script $8550, op $96 Col_PlayerOnly) fires on player contact, not on shots.
  Flying onto it advances area 8->9, 9->10, and so on.
- Route: 9 -> 10 -> 11 -> 13 (gargoyle $9A) -> 12 (multi-head dragon, sorcerer $DA, final boss $DC killed with bombs).
  This leads to MainState $1A: ending picture, story text, "The End", staff credits and "PRESENTED BY NAMCO".
- Scenarios: S10 and S11 are now visited; new S12. Snapshots are in analysis/redirect/r2-a1/snapshots/ (idx9_start, idx9_stone_room,
  idx10_start, idx12_start, idx12_after_boss1, ending_start). Tools: st12.py, progress.py (touch=8b), touch.py, endrun.py.
- The ending run was not traced (traced emulation runs at about 270 frames/min). The ending code is already classified, so a trace
  would only upgrade provenance.

## Recommendation
**Another round.** Disassembly should review L012 (possible 100% classification). Commentary should apply L013 and the new
gameplay facts. The next redirect should then only need a final check. This is not a terminal handoff.

## Deferred avenues (reasons)
- Gold-dragon path end (NextAreaGold), sound test, continue screen: no unknown bytes depend on them, and the main ending is visited.
- Static hint, not verified at runtime: the MS0E "EndingInit" name is probably wrong. The bank 12 $91F9 `FF 26 0E` in the type-$F9
  script spawned by MS21_ScoresScreen enters MS0E, and the real ending is MainState $1A. Commentary should mark it tentative.

## Rejection review (compact)
See analysis/redirect/r2-a1/notes.md "Rejection review":
- The prior L012 rejection relied only on the lack of a reference, which rules out a known caller but not the code role. The
  combined constraints support a code proposal, and the data alternative has no support.
- $C15C is the weaker of the two (one byte). The reviewer may reject it independently.
- The earlier gameplay blocks came from wrong premises (the input pattern and the warp trigger). Both are corrected and have been
  visited.
