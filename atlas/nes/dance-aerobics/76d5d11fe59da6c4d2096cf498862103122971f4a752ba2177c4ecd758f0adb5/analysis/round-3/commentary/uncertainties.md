# Commentary uncertainties

Round 2 commentary (2026-11-30), carried from round 1 (analysis/round-1/commentary/uncertainties.md)
and updated for pass-002 and the round-1 redirect findings. Mechanics are described in source;
these are the interpretations that remain open.

## Unknown ranges (classification unchanged; rejection review in analysis/handoffs/round-001-redirect.md)
- $AEA2 (file 0x6EB2, bank 2/3): single $60 after PadMarkerSprite. No pointer/entry/indexed base
  reaches it; DrawOnePiece reads only +0..+3; 0 fetches/reads at runtime. Dead RTS vs stray byte
  cannot be discriminated. Source note at the Unknown header.
- $F858 (file 0xF868, fixed bank): single $60 between PlayDmcSample and DelayLoop; same evidence.

## Resolved this round
- $B14E-$B154 is code (SetStateFromA, return continuation of the result handlers).
- $AE9E-$AEA1 is the PadMarkerSprite piece.
- Menu mapping (round-1 "conflict" was a misreading): ModeChoiceLevel/Scene are indexed by GameMode;
  pad buttons 1-4 = Dance Aerobics / Pass Stamp / Pad Antics / Aerobic Studio (GameMode 0/3/1/2).
  Level 8-11 = Aerobic Studio (scored, Level bit 3); $80+n = Pad Antics game n.
- A class ends at the move-list terminator (PhaseEnd_SessionDone); RoutinesLeft is display-only.
- Select during a Dance Aerobics class counts as a pass; passing at Level 7 shows the crown ending,
  sets GameMode 3 and the results screen then returns to the title.

## Semantics left tentative
- (Resolved round 3) Level 3 RoutineCounts 16 = 8 x its 2-move list via ClassRepeat (normal +
  mirrored); confirmed by the round-2 redirect natural Level-3 run (L009); pass-003 map evidence fixed.
- MoveListPtr 13th word ($AC75) needs Level 12 (known writers give 0-11; no proven bound).
  MoveVariantPtrs entry 0 ($0008): PickMoveVariant skips code 0; 0 reads in one traced Level-0 class
  end (L010). Both described as probably unused; scenario-limited, not proof.
- Pad Antics sub-games 0-2 are tentatively Tune Up / Mat Melodies / Ditto (by behaviour:
  free play / melody following / random notes); not confirmed at runtime.
- Sound driver: note length codes (SndCalcNoteLen, SndCalcLenBits) and the transpose/scale
  stepping are documented mechanically only; musical note values are not established.
- Dance engine: step/phase handler names (Beat_*, StepEnd_*, IdleEnd_*, PhaseEnd_*) are derived
  from their effects on DanceFlags/BeatLimit/RoutineStep; per-class table extents (ClassMsgFlags,
  ClassTempo, ClassBeats, ClassRepeat) are bounded by the next consumer label, not an encoded count.
- SessionFlags bits 4 and 3 are tested ($58/$90 masks) but no writer exists in the source.
- Var0486 (cleared at session start) and RamStringFlag/$0428 (Static NMI path) have no other known user.
- ShowScoreBand lets controller 1 Select + d-pad override the score (looks like a test feature).
- Static caller-less routines Multiply8 $F99A, DrawSpriteDefXY $FA5B, Mmc1WriteChr1 $FD41 (L004).
