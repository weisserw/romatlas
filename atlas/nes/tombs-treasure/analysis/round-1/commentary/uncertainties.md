# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

Both gaps retain their original status. The following questions complement the [investigation](../analysis/investigation.md) without changing its classifications.

- File $0AAD4, page two $AAC4 with banks [4,5,30,31], source/game.asm line 1907. PrimeDirectionStrip balances its pushes and tail-jumps to ShowDirectionMessage. The lone return could form a separate entry or a redundant tail. Compare other balanced wrappers, return targets and indirect dispatch words against an independent data interpretation. The next slot explicitly selects PollDirectionStrip one byte later.
- File $1335B–$1335D, page four $B34B–$B34D with banks [8,9,30,31], line 7768. WriteKeyboardTile tail-jumps to CommitMenuWrite. It directly indexes KeyboardGlyphs after the gap. ConvertNameKey and FindNameKey translate the displayed blank and a text space elsewhere. Check whether an independent call contract for a space result or a record family accounting for all three prefix bytes can distinguish those interpretations.
- FieldBits has row-like content, but DrawSector selects a different directory. The exact grouping of this earlier region remains open. The row-packing helper's natural caller, the pose burst initializer and several special mode entry conditions remain uncertain. The comments preserve their mechanical contracts. Resource and script lists describe known reader formats, without assigning scene names or claiming every combination occurs. Sound phrase divisions and individual flag meanings beyond the identified tests remain tentative.
