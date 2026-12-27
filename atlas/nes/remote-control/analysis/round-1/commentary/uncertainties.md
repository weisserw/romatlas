# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

- [AfterCharacter and the gap](source/game.asm#L10799) end at physical $1F6C0, CPU $F6B0 in PRG 15. The separate hook calls stop at $F6AF. The following routine starts at $F6B1. An RTS encoding alone cannot decide whether the byte is another hook. Redirect can compare the direct calls against every handler-minus-one address and the text cursor edge contracts. The dispatch does account for several other single-byte handlers. See [prior structural review](../analysis/pass1-notes.md).
- Song options, the separate saved pair, several escape options and the intended use of repeated $32 bytes remain unclear. Comments describe their storage or observed layout. The compressed quiz and scene archives, audio streams and CHR pages are not claims about use of every record.
- [FindWinner](source/game.asm#L4731) searches the rank flags without checking occupancy. The artificial endgame visits do not establish correct ranking for every seat configuration. The conditional reset stubs are upper-window contracts only.
