# Commentary uncertainties

The source states these points in ordinary tentative wording. None affects classification or the rebuild.

## Settled in the redirect passes and the final editorial pass (leads in analysis/leads.json)
1. Computer strength: levels 1 and 2 choose the same moves, and so do levels 3, 4 and 5. Follows from the compares; equal
   results on 8 boards.
2. SearchReplies clears the source of an answer by the last move list entry the search read, not by the best move. Only the
   lists of cells 40, 41, 47 and 48 end with a copy, so the source is cleared unless the answering player's last piece stands
   there. This cannot change a choice between two players. On random boards the model's choice changed in 63 of 300 cases with three players and 84 of
   300 with four; the ROM made the predicted choice on both boards tried.
3. Equal scores in the search, the burst sound and the spark type follow bit 7 of RandomCallCount, not a random bit.
4. Old top edge tiles of a listed cell are drawn but covered in the same blank by the cell above.
5. BonusCell 49-255 gives no bonus cell. The first game after power-on has cell 11 unless a demo or the editor came first.
6. The idle music restart does reset the turn clock, but only after 74 seconds, longer than any limited turn (at most 37).

7. Sprites past a screen edge are hidden and wrapped ones shown, on both sides (R2-T1).
8. ClearPatternTable1 can leave one page of $80 (R2-T2). The page seen, $1D00, comes from one emulator run; the timing on a
   console may differ.
9. An extra-turn prize moves the player to pad 2 when slot one is a computer and there is no four-player adapter (R2-T3).
   That this is a slip is a guess.
10. Reels, fireworks and the sign count loop passes (R2-T4). The frames per pass were measured in the emulator, in one run
    each.

## Read from the code, or run only in part
1. Record flag $10 (REC_COMPLETE): a nonzero RecordFlags after a clip skips the capture and landing clips. The code is
   clear; that the three flagged clips already draw the landing is inferred from this.
2. Reset stub entered in bank 1: X from $16 to $80 works; $16, $50 and $80 were run and reached Reset, $81 and $F0 did not.
   Whether a console ever starts with one of banks 0-6 at $C000 is not known.
3. ResetStub in bank 7 seems unused: that bank's vector is Reset and no reference to the stub was found.
4. CheckCursorArrival compares A, the high byte of a node address, with CursorNode. That the programmers meant Y is a guess;
   the effect, a pause that restarts while the cursor rests, follows from the code.

## No reader or use found
- RAM: $0D, $3F, $5F with $035A, $B6, $EC (only saved and restored), $F9, $05AF, $05B6, $05B7, $05BA, $7B05. All have names that
  begin with Unread or Unused, except $0D, PauseCheckMarker.
- ROM: the word table at bank 0 $AE59, bytes $C8E5-$C8E8, the sound stream at bank 1 $B10A, sound $14 (its
  note $3F reads past PeriodTable), and the last bytes
  of the unpacked SearchTables ($7927-$795E in RAM).
- Sound command $9x stores one byte that nothing reads; no stream uses it.
- The path for 16-pixel sprite rows (SpriteRowStep $10) is complete but never selected.
- Without a known caller: UnreachedJumpToValidate, CountEmptyCells, UnusedReturnAfterReplies, FlashBoardHoles,
  UnusedReturnAfterDecompress, UnreachedJumpBeforeRising, UnreachedJumpBeforeBurst, UnreachedBonusJump.

## Names that rest on limited evidence
- Move clips and move sounds are named by their place in the 5x5 move tables, television clips by their number.
- Compressed tile blocks are named by the clip that uses them. The single pictures were not described one by one.
- Note names in sound streams assume the period table entry given by the sound header.
- Script comments and names such as SignFrameDeltas use frame for an animation frame or picture. It can last several video
  frames.
