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
- Level 3 has RoutineCounts 16 for a 2-move list (others = 4 x length); attributed to its
  ClassRepeat entry (moves danced normal + mirrored). Not checked at runtime. The phase-1 region
  evidence for MoveList_L3 states "length x 4 = RoutineCounts[3]", which is inaccurate.
- MoveListPtr has a 13th word ($AC75) and MoveVariantPtrs entry 0 is $0008; no consumer known for either.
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
