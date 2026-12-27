# Commentary uncertainties

## Pass 002

- [Manual Data](source/game.asm#L10799) covers physical $1F6C0 only, CPU $F6B0 in fixed PRG 15. The [redirect review](../analysis/redirect/r01-text/review.md) found calls through $F6AF and a direct call to $F6B1. Neither the escape dispatch nor the adjacent hooks establish a fifth slot. The [manual exception](../analysis/pass2-notes.md) leaves the byte's purpose, structural role and reachability open.
- Song options, the separate saved pair, several escape options and the intended use of repeated $32 bytes remain unclear. Comments describe their storage or observed layout. The compressed quiz and scene archives, audio streams and CHR pages are not claims about use of every record.
- [FindWinner](source/game.asm#L4731) searches the rank flags without checking occupancy. The artificial endgame visits do not establish correct ranking for every seat configuration. The conditional reset stubs are upper-window contracts only.
