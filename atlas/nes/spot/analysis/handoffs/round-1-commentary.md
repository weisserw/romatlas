# Round 1 commentary handoff

- Input: pass-001. Phase-1 map, state and before/ unchanged. Structural corrections for the map: none.
- Result: commentary/source/ (23 files) covers the whole ROM and rebuilds it byte for byte (commentary/verification.json).
  commentary/reading-after.asm is the same source in one file. Remaining ranges: none.
- review.json: 596 regions and 291 code units reviewed; editorial_audit pending, final audit not run.

## Corrected from phase 1
- Record flag $10 is REC_COMPLETE: the clip already shows the landing, so capture and landing clips are skipped. Set on
  FreeMoveClip, StepDownClip and StepUpClip.
- Sound command $9x stores a byte that nothing reads. No stream uses it.
- Sound $19 holds only silent streams: SOUND_STOP_ALL.
- PeriodTable has 72 notes (C2-B7) and eight unused $FFFF words, not 80 periods.
- The start of the reset stub in bank 1 is overwritten; its reset vector points at data.
- Renamed: CaptureClipA/B to CaptureOpeningClip/CaptureFlipClip, DecompressTo6000 to DecompressToScreenBuffer,
  ClearNametableRowsA/B/C to ClearRows8To12/13To17/18To23, MoveSparkRound to MoveSparkAlongArc, IncrementPointer3B to
  AdvanceDeltaPtr, SoundCommandSetFlag to SoundCommandStoreByte, CaptureWithoutClips to FinishCompleteClip.

## Questions for redirect
Static readings worth a bounded run; details in commentary/uncertainties.md.
1. Do levels 1-2, and levels 3-5, choose moves in the same way?
2. Does SearchReplies mispredict the source piece because it uses MoveKind of the last tried move?
3. Are old top edge tiles visible when BuildTopEdgeTiles takes the listed path?
4. Is there no bonus cell when BonusCell is 49-255?
5. Does restarting the idle music reset the turn clock?
6. Can any input reach sound $14, SpriteRowStep $10 or the eight routines without a known caller?

## Notes for later phases
- commentary/source/ is authoritative. Do not rerun commentary/tools/build_source.py after hand edits.
- No new toolkit issue; TK-001 stands.
