# Redirect r1-a: static findings (input checkpoint pass-001)

Source: commentary/source/game.asm (commentary round 1) and input/game.nes
(read-only). CPU context everywhere: prg_banks [0,1,0,1].

## SF-1 ScoreFieldDescs $C00A extent (lead L3-c00a-extent)
- Consumer DrawScoreField ($C18x): y = ((nibble+1) & $0F) * 4, rejected when
  (nibble+1)&$0F >= 9. Digits read from HighScore+y+3 downward.
- All direct callers pass immediate Tmp0 values: DrawScores `#$F0` and `#$81`,
  AddPoints tail ($C1EC..) `#$F0`/`#$F1`. DrawScorePair draws the low nibble then
  the high nibble. Nibble domain = {$F, $0, $1, $8}: $F -> y=0 (high score $20AE,
  HighScore $40-$43), $0 -> y=4 (P1 $20A3, Score $44-$47), $1 -> y=8 (P2 $20B8,
  Score $48-$4B), $8 -> 9 rejected (used as "no second field" in `#$81`).
- The only other route is PpuTaskHandlers entry 4 (DrawScorePair via RunPpuQueue),
  which has no enqueuer (SF-2). Bytes: 20 ae 06 00 / 20 a3 06 00 / 20 b8 06 00.
- Following bytes $C016.. are independently code (RunPpuQueue, contiguous static
  decode, falls into observed code). Conclusion: 3 records, 12 bytes, exact; the
  `cmp #$09` limit is a range guard, not a table length. No map change needed;
  the region boundaries already match. Lead L3 -> verified.

## SF-2 RunPpuQueue/EnqueuePpuTask $C016/$C056 and PpuTaskHandlers $C000 (lead L2)
- No jsr/jmp operand, data word (either $C0xx or $80xx alias, target or target-1)
  or immediate lo/hi pair references $C016 or $C056 anywhere in PRG except the
  self-referencing return push inside RunPpuQueue ($C03B/$C03F).
- PpuQueue $0300-$032D is written only by RunPpuQueue itself (clears the slot it
  consumed) and EnqueuePpuTask. Reset clears RAM to 0, so the queue is empty
  forever unless EnqueuePpuTask runs.
- Conclusion (reachability only): no static route reaches either routine; table
  $C000 is read only by RunPpuQueue. Structural code/data classification is
  unchanged (contiguous decode, handler words point to established routine
  entries, the $BFFE alias read matches 5 words). Runtime: not fetched in the
  natural real-game scenarios of this redirect (see coverage results).

## SF-3 ScoreAreaState $A1 / ScoreAreaSwap $E888 (commentary question 2)
- Writers of $A1: `sta ScoreAreaState` with A=0 at StartWaveCommon ($D0xx) and
  StargateWarp ($D4xx); indexed clears $A0+x (x=$2F..0) at $D059 store 0; inside
  ScoreAreaSwap: #$01 (@showA, reached only when state == 2) and #$FF (@pending,
  reached only when state is nonzero). Reset clears $0000-$07FF to 0.
- No writer produces a nonzero value from state 0 and none writes 2, so $A1 is
  invariantly 0 under all direct writers; $E897-$E8CB (@showA/@pending) cannot be
  reached. Limit: indirect `sta (ptr),y` stores into zero page were not exhaustively
  excluded (none target $A1 in known pointer setups). Structure unaffected (code is
  a well-formed continuation sharing the routine's exits).
- Note: the observed head of ScoreAreaSwap tests Left/Right and then returns on
  both paths (`beq @done` / fallthrough to `@done: rts`).

## SF-4 Static islands (lead L4-static-islands)
- $C161 CopyToOam (prologue of CopyBytesDown), $CE47 PlaySoundFromY (sibling of
  observed PlaySoundFromX/PlaySound), $D6A9 SweepScoreIndex (jumps into
  SmartBombSweep_award), $F8A5 SetPulse2SweepVol (sibling of SetPulse1SweepVol),
  $F8D1 SetPulse2AndNote (jsr then falls into SetPulse2Note), $C25D SubtractPoints
  (PpuTaskHandlers entry 2, falls into AddPoints).
- Byte scan of PRG: no jsr/jmp/word/immediate-pair reference to any entry (or
  entry-1) except $C25D in table $C000. Structural evidence: each is a short entry
  that flows into established code with the same register contract as its observed
  sibling. Reachability: no caller (library-style alternate entries). L4 -> closed
  (reachability negative; classification unchanged).

## SF-5 $F90A-$F919 and song 0 (commentary question 4)
- Only absolute reads into $F900-$F91A are `lda $F919,y` (SfxSweepA) with
  y = SfxParam in 1..12 (set to $0C, decremented, reload on 0). So SfxSweepA's
  effective cells are $F91A-$F925 and SfxSweepB's (`lda $F925,y`) $F926-$F931;
  $F919 itself is never read. $F90A-$F919 (16 bytes: 18 1a 1b 1a 19 19 18 18 17
  17 16 16 15 15 14 16) has no reader: a 16-entry table shape matching the 0-$0F
  SfxTimer domain, probably vestigial. Generic Data classification stands;
  commentary may extend SfxUnreadBytes to 16 bytes / note $F919 unread.
- Music loader: CurrentSong = HighestSetBit(request bits); `tya; bne @loadHeader`
  sends song 0 to @stop, so MusicIndex[0] and song 0's header ($FE5D) are never
  read. Requests in code: $10-$13 only (songs 0-3; $10 = stop). Song 0 header
  points at $FE71 (start of MusicStreams); whether other songs share those stream
  bytes was not checked (classification unaffected: music data).

## SF-6 No ending in code
- StartNewWave (Var37=3) only increments WaveNumber and DifficultyTier (capped at
  3); WaveNumber is compared only against 8 (bonus multiplier). No terminal/ending
  screen or wave cap exists; the only terminal state is game over -> title.
