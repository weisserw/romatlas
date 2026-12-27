# Pass-002 uncertainties

The user authorized two one-byte Manual Data exceptions in fixed PRG [0,1,2,3]. Both have unknown meaning. Either $60 could be a separate return stub or inert data.

* [AfterFrameWaits](source/game.asm#L4174), physical $2D1E, CPU $AD0E. EnableNmi returns before this byte and FormatCountdownHex starts after it.
* [BeforeHelpBranch](source/game.asm#L5196), physical $4DA9, CPU $CD99. The poll loop jumps back and the help branch skips this byte.

The [prior redirect](../analysis/redirect/r1-control/review.md) checked direct references, split vectors, computed returns and index bounds. There is no known entry or conclusive inert-byte pattern. Revisit if independent evidence appears. Neither classification establishes execution.

Score initialization reads into the following prompt before overwriting overlapping name storage. The prompt boundary remains intact. ScreenRecordTail, byte zero of piece records, order stream boundaries within songs and uses of blank CHR slots remain unclear. Some menu actions and alternative routines have only static support.
