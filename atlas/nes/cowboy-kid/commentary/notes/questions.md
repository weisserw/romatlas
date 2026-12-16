# Redirect questions raised during commentary (round 1)

- Q1 (bank 30 $D27B / JV $C0AE): the disassembly investigation treated $D27B as a PRG
  pair select (R6=b, R7=b+1). Mechanically it writes bank-select $80/$81 = CHR R0/R1
  (2 KiB at PPU $1000/$1800 with A12 inversion), not PRG R6/R7. Check whether any static
  bank context in maps/current.json was derived from a `lda #n; jsr $D27B/$C0AE` before
  a call into $8000-$BFFF (PAIRSEL8 in analysis/tools-round1/sdis.py); such contexts
  would be unsupported. Bounded check: grep the static roots for that pattern.

- Q2 (bank 10 sound driver, lead L008): MusicCmdTable ($81DD) and SfxCmdTable ($8680) are
  RTS dispatch tables (word = handler address, pushed minus 1).  Targets $827C, $8287, $8422 (music commands
  $81/$82/$8F) and $8711, $87C2 (effect commands 2/7) are still UNKNOWN ranges although the
  sibling targets are classified code.  Candidates for static classification via the
  jump tables.
- Q3 (commentary correction): RAM $0163-$0166 / $06FB were named CameraTarget /
  ScriptedScrollActive; the readers (event $E1, FarCalls 8/9 in bank 17) show a
  background CHR animation (BgChrAnim / BgChrAnimActive).  Names corrected in commentary.

## Round 2
- Q2 resolved in pass-002 (L008 handlers classified; named MusicCmd81_VolumeUp,
  MusicCmd82_VolumeDown, MusicCmd8F_DropRepeat, SfxCmd2_VolumeAdd, SfxCmd7_WaitAdd).
- Q4 (optional, bounded): CheckStageTimeUp (bank 31 $F15F) calls $8075 = JT_GameOver when
  pair $0E is mapped.  A bounded run letting the stage-1 timer expire would confirm that
  pair $0E is mapped there and that time-up means game over rather than a life loss.
- Q5 (optional): $0139 bit 0 restricts UpdateEnemies' AI step (bank 24 $80CA); writer/role
  not identified.

## Round 3
- Q4 resolved (lead L012, r02-a run R7): with the timer at 0:01, CheckStageTimeUp reached
  $8075 in bank 28 (JT_GameOver) and the title screen followed.  Time-up ends the game.
- Q5 resolved (L012): $0139 is FramePhase, a 2-bit counter stepped by UpdatePlayers; bit 0
  splits the enemy AI step between slot $40 and the other slots on alternate frames.
- No new questions.  Open optional item (from L011): the stage-5 tent arena ($3C) fight did
  not start after an artificial warp; the tent-entry contract is unknown.

## Round 4
- The round-3 open items (stage-5 tent contract, stage-8 pitfall-off trigger) are resolved by
  lead L015 (exit-record byte 4 = destination event script).  No new questions.

## Round 5
- The round-4 open items (text-table lengths, exit-record bytes 4/5 in 4-byte ExitSearchMode)
  are closed by pass-005 (L016) and a source check of SearchAreaExit/ReadAreaEventAndSpawnList.
  No new questions.  Still optional: the user of stage-3 script $0D, and the text pointer
  tables of ObjectPairTable entries 0/1/5/6/8/9 (low prospect).

## Round 6
- The text tables of ObjectPairTable entries 0/1/5/6/8/9 (and 10/11) are closed by pass-006
  (L017) and labelled.  No new questions for redirect.  Still optional: the user of stage-3
  script $0D, the role of area $AB (entry 9) and interior text id $2C.

## Round 7
- L018 applied (ExitSearchMode is a 1-based fixed exit-list selector; EvtCmd_F2_TakeExit takes the
  first record of that list and its destination reads the following two bytes).  No new questions.
  Optional only: whether normal play reaches the stage-6 F2 chain ($7A -> $79) with the other
  player slot in state $E0/$01 (low prospect, no structural impact).
