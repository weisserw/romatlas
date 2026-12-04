# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Game-meaning names for campaign RAM ($0554-$0686) are inferred from the status
  and buy/transfer screens' text arguments and from the turn logic; LordRelations
  layout (6x8), TerritoryFlag57A, Var3E, Var49B, FrameLoopExit and RescueState
  remain partly unclear.
- MenuActionTable order (tournament, conquest, raid, buy army, read map, pass)
  matches the on-screen menu order; individual zone ids were not traced at runtime.
- Object-script opcode semantics come from the handlers only; no script data has
  been decoded (scripts live in unclassified bank 10-14 ranges), so opcode
  purposes such as "probably a block frame" in ObjOp5C_HitTarget are tentative.
- Sound engine field meanings (channel structure, instrument record) are from
  the code; InstrumentTable ($F7F0) is in an unclassified range.
- Bank-14 battle/siege routines are summarised at routine level; their inner
  formulas (casualty scaling, icon selection) are described only broadly.
- IdleFrameLoop after GameFlow is unreachable in practice (GameFlow never returns).
- $D4F2 `lda HideAllSprites` reads a code byte; probably a JSR typo, harmless.
