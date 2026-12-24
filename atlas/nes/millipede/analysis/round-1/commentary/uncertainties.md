# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 findings

- In [the transform](source/game.asm#L2309), the fixed alternate pair reaches the shared store. Its callers remain unclear, as do those for [the pulse prefix](source/game.asm#L7653) and [the extra shift](source/game.asm#L7705). The latter computes Y minus floor(Y/32) and the shorter path Y minus floor(Y/16), correcting the original labels. The [short noise gate](source/game.asm#L7917) normally branches over a zero load. A viable path through that load remains unconfirmed.
- [Video capacity](source/game.asm#L7097) tests A, including any reserved digits. In two natural windows, [90 comparisons](../analysis/redirect/r1-a/video.log) peaked at 48 and 14, below the 63-byte cutoff. Dropping the helper return unwinds a number update safely to QueueHud. An overflowing QueueBlock would return through saved registers. No such overflow has been established.
- [Redirect analysis](../analysis/redirect/r1-a/handoff.md) established uninterrupted voice spans and the four indexed chirp controls. The fifth control and spare note pair have no demonstrated selectors. Code bytes also supply the first noise period and [pulse envelope restart](source/game.asm#L8381). Interruptions can shorten the tune reads.
- Actor names describe movement or field effects. Species and some state combinations remain uncertain. The command table supports subtraction even though identified award producers select only add, compare and display.
