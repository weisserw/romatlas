# Round 2 commentary handoff

**Status: COMPLETE** (current-source readability on pass-002; not final editorial acceptance -
editorial_audit stays pending and `commentary.py audit` was not run).

Input checkpoint: pass-002 (maps/pass-002.json = maps/current.json = analysis/state.json, sha256 7f2a4df6...).
The map differed from the round-1 frozen baseline (4add4452...), so the whole round-1 commentary was moved
to analysis/round-1/commentary/ and `commentary.py prepare .` built a fresh baseline (500 scaffold entries).
Classification (separate metric): 100.00%, 65552/65552 bytes, 0 unknown.

## Scope covered
Entire current source: header, PRG $8000-$FFFF (all code, data, padding, vectors), CHR image.
- Carried: round-1 commented source; old/new before/game.asm differ only in the five pass-002 regions.
- Rewritten: $92E0-$92E2 OrphanRts_92E0, $9E88 OrphanRts_9E88, $FC1E-$FC1F OrphanRts_FC1E (L001, conf 0.6,
  no caller, reachability unresolved); $F2A7 PrintMusicLabel, $F2AD PrintSoundEffectsLabel (L005, no caller).
- Redirect comment fixes: L006 ($D418-$D46C = body of room list 32; split from sound cmd $63's stray store,
  now StrayRomStore_D418); L007 (QuitToTitleRequest inert, observed artificially; RoomExitDir 74 entries;
  level-end list $D658 shared by RoomPtr entries 15/39/74/75).
- Readability gaps from round 1 closed: 113 generic @skip/@loop/@next labels renamed (plus 4 delay-loop
  @loopNextIndex in the NMI CHR-split routines); 26 raw RAM operand uses (18 addresses) replaced with
  WriteOnly_XXXX symbols plus a block note; 13 header comments added at mid-routine entry labels.

## Readability assessment
395 global labels, 693 branch labels (0 generic), 356 symbol definitions (hardware, constants, RAM incl.
16 WriteOnly_* entries). No raw RAM/absolute address operands remain in code. Examples:
UpdateWallHazards @clearAllHazards/@updateHazards/@nextHazard; UpdateRisingPairs @pairMovingUp/@pairMovingDown;
NmiDifficultyScreen @delayOuter1/@delayInner1 (timed CHR split); ProcessBgHit @useTileA6..A9.
Remaining minor style: some round-1 auto names are mechanical but specific (@loopCheckTimes4, @nextIndex,
@loopStorePPUDATA); ~39 internal entry labels (*_Return, loop heads) have no own header comment, covered by
their routine's header. Acceptable; revisit only at final editorial cleanup.

## Verification
`python3 /root/romatlas/scripts/commentary.py verify .` -> byte_identical true, rom_sha256 5e80795c...af1a,
source game.asm sha256 d0b2d2bfdcf8922315a9965b52e8a6775faaceef24fe9da96fcb953c8420b255.
`commentary.py read .` refreshed commentary/reading-after.asm.
review.json: 500/500 entries reviewed, 599 units reviewed; editorial_audit pending.

## Artifacts
commentary/source/game.asm, commentary/review.json, commentary/progress.md, commentary/uncertainties.md,
commentary/reading-after.asm, commentary/verification.json; archive analysis/round-1/commentary/;
helpers analysis/scripts/round-02-commentary/ (labels.py, generic-labels.map, carry_review.py).

## Remaining gaps (semantic only, no readability backlog)
- L002 record boundaries: $BE76-$C5DC, $CA65-$D68E, $D8D5-$DDEA, $DE83-$EC1F (bounded by pointer tables).
- L003 music stream extents $F8CC-$FB68.
- L006 $FFB7-$FFBA: generic data, no consumer.
- Write-only RAM roles ($04, $22, $2B, $03F1-$03F2, $0460-$0467, $0480, $0508-$0509, $05FA, $0665,
  $066F, $0681, $072C-$072E, $0732, $07FD).

## Questions for redirect
1. Level-end numbering (L007): RoomPtr entries 15/39/74/75 point to $D658, but DrawRoomFinish's bonus test
   uses RoomNumber 16/40 and RoomPtr is indexed by RoomNumber after the flip's `inc RoomNumber`. Bounded
   check: break on DrawRoomStep's `lda RoomPtrLo,x` ($9300) while entering the level-1 end room and record
   X and RoomNumber; confirm which RoomNumber displays $D658. The redirect evidence also quotes
   RoomExitDir "room 16 = up" which is entry 14 (RoomNumber 15), so its room numbering may be +1.
2. How a level-end room is left (S14) - unchanged.
3. Write-only RAM: an indirect-access scan ((zp),y with pointers into $0400-$07FF) could confirm the
   WriteOnly_* bytes are truly unread; low priority.

## Toolkit
No new toolkit issues.
