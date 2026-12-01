# Round 1 commentary handoff

Status: COMPLETE for current-source readability (round 1). Editorial audit (final acceptance) not run, by design.

## Checkpoint / verification
- Baseline: pass-001 (maps/current.json == maps/pass-001.json; commentary/manifest.json, frozen commentary/before/).
- Fresh verify at handoff: `commentary.py verify` -> ok, byte_identical true (commentary/verification.json, game.asm sha256 b661ac1a...).
- Reading copy refreshed: commentary/reading-after.asm (reading-before.asm frozen).

## How the source is produced
- commentary/source/game.asm = analysis/tools/commentary/annotate.py `build` applied to commentary/before/game.asm + commentary/annotations.txt (labels, RAM/HW/MMC3 symbols, header comments, data-table labels, block notes, PRG-pair contexts). Edit annotations, rebuild, verify. `dense BANK`/`list BANK` give compact listings; `todo` lists unnamed entries (currently none).
- review.json refreshed by analysis/tools/commentary/review.py: 1092/1092 scaffold entries reviewed with summary+source, 511 units; editorial_audit pending.

## Scope and readability
- All code (banks 5, 6, 8, 10-15; 34,261 B) read and commented at routine level: 659 named labels, ~430 header comments, all JSR targets/orphan entries named, remaining branch targets given structural names (<Routine>_Loop/Skip/ReturnN). ~200 symbols; all cross-bank calls resolve to the mapped bank; 5 numeric operands left (explained).
- Data: 52 tables labeled from consumers; every data/padding/CHR region has a block note.
- Assessment: readable at routine/module level; branch-level naming is structural rather than semantic inside long routines; game meanings marked tentative where inferred.

## Examples
- Reset/MainLoop/RunMatch, NMI (Nmi_GameClock, NmiPaletteFade), TitleScreen menu, ShowMessageBox (bank-13 MessageTexts), RunKickoff.
- Robot AI: UpdateRobots -> RunRobotScript (3-byte command interpreter, opcodes documented), CheckRobotCollision (tackles), ResolveContact.
- Sound: SfxTick (jmp-indirect step handlers), StartSong/MusicTick (NoteTable $F263); PCM speech PcmPlaySample_b6/_b8.

## Findings useful for redirect
- Lead L1 resolved statically: clock = $0669 min / $0670 sec / $0671 ticks (rate $06E0), ClockRunning $0672, ClockStopped $06B2, Period $0673; IsPeriodOver/PeriodEndScreen/ShowFinalScoreScreen in bank 14. Patch $0669/$0670 to reach period end / halftime / game end.
- Lead L2: the bank-12 $9107 `jmp ($00AD)` is the sound-effect sequencer (SfxScriptPtrs $9183), not a game script; the robot behavior scripts are in bank 11 ($A090 table, interpreter $B40C).

## Structural questions for redirect (see evidence-policy.md)
1. Bank 12 $903C-$9044 (phys 102476-102484) is inside a Code region but is read as $FF-terminated frame tables by ExplosionAnimation (`lda $903C,x`, `lda $9040,x`); check and split to Data.
2. Bank 11 $BD00-$BFFF (phys 97776-98319): ShowLogoScroll copies $300 bytes from $BD00 (pair 5); the 548-byte "$00 padding" at $BDDC is probably logo nametable content.
3. Bank 13 $B4CB-$BF65 (phys 111835-114549): likely music streams; bound per SongTable header ($B399, self-relative offsets, loop flags $B3A7).
4. Bank 11 $A000-$A960 (phys 90128-92528): behavior pointer table at $A090 + scripts; bound table/scripts by interpreter format.
5. Static routines with no caller (reachability): $E5BB/$E5D3, $ED2F, $F5DC, $D174/$D180/$D1CA, $BC6D (bank 11), $8158 (bank 10), $E424, $E50A.

## Unresolved meanings / remaining gaps
- No unannotated source ranges remain. Unresolved roles: bank 5 $A749-$A7FF, bank 11 $BCED-$BCFF, bank 13 $A000-$A013, bank 15 $F745-$F784; individual screens in banks 0-5 not split. Details: commentary/uncertainties.md, commentary/progress.md.

## Toolkit
- TK-003 added (NES generator emits no branch/jump target labels). analysis/toolkit-issues.md.

## Disk
- ~2.0 GB free; commentary/ 7.6 MB; no scratch outside the workspace; no processes left running.
