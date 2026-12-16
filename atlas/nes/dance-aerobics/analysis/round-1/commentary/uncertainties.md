# Commentary uncertainties

Round 1 commentary (2026-11-30). Mechanics are described in source; these are the
interpretations that remain open. Source line numbers refer to commentary/source/game.asm.

## Phase-1 unknown ranges (classification unchanged; for redirect)
- $B14E-$B154 (file 0x715E, L001): SessionEnd pushes $B14D at $B13B-$B140 and then
  RTS-dispatches SessionResultHandlers ($B15C); every handler returns with A = next
  GameState (1/3/6), so the handlers' RTS lands on $B14E (`sta $25 / lda #0 / sta $24 / rts`).
  Strong control/stack evidence that this is a return-continuation code entry (banks 2/3).
  Source refers to it as the constant SetStateFromA.
- $AE9E-$AEA2 (file 0x6EAE, L002): DrawPadMarkers sets ArgPtr = $AE9E and DrawOnePiece/
  WritePiece read exactly 4 bytes (dy 8, dx 4, tile $8C, attr 3) -> a sprite piece.
  $AEA2 ($60) has no consumer found. Source constant: PadMarkerSprite.
- $F858 (file 0xF868, L003): no new evidence; lone $60 between two routines.

## Semantics left tentative
- Menu mapping: ModeChoiceMode/Level/Scene (index = first set bit of pad row 1: button 1 -> 0
  ... button 4 -> 3) give modes 0/3/1/2 and levels 0/$80/8/0. Statically, Level bit 7 (Pad
  Antics, AnticsTask) is only reached via the $80 entry when a Pass Stamp entry does not match;
  mode 1 runs the dance engine with Level 8-10 (scoring classes). This conflicts with the
  round-1 gameplay note's menu labels; which on-screen item is which mode is unverified.
- Pad Antics sub-games 0-2 are tentatively Tune Up / Mat Melodies / Ditto (by behaviour:
  free play / melody following / random notes); not confirmed at runtime.
- Sound driver: note length codes (SndCalcNoteLen, SndCalcLenBits) and the transpose/scale
  stepping are documented mechanically only; musical note values are not established.
- Dance engine: step/phase handler names (Beat_*, StepEnd_*, IdleEnd_*, PhaseEnd_*) are derived
  from their effects on DanceFlags/BeatLimit/RoutineStep; the per-class table extents
  (ClassMsgFlags, ClassTempo, ClassBeats, ClassRepeat, MoveVariantPtrs) are bounded by the next
  consumer label, not by an encoded count.
- SessionFlags: bit 7 (skip Power Pad) and bits 6/5 (over/failed) are clear; bits 4 and 3 are
  tested ($58/$90 masks) but no writer was identified in this pass.
- Var0486 (cleared at session start) and RamStringFlag/$0428 (Static NMI path) have no other
  known user.
- ShowScoreBand lets controller 1 Select + d-pad override the score (looks like a test
  feature); not exercised.
