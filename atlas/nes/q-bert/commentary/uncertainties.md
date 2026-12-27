# Round 3 · unresolved meanings

[Manual exceptions](../analysis/manual-fallback.md) in fixed PRG slots [0,1,2,3] carry no execution view. [Prior checks](../analysis/redirect/r2-exits/results.md) found no independent entry or storage layout to distinguish a separate RTS from residue in either case.

* [AfterAppend](source/game.asm#L732), file $01DE in bank 0, follows a return and precedes the next known entry.
* [PauseGap](source/game.asm#L2507), file $21CF in bank 1, lies between the sound transfer and the resume target.

No new structural lead. The [previous uncertainties](../analysis/round-2/commentary/uncertainties.md) about demo playback, pair usage, audio and scratch ownership still apply. The [climb stack question](../analysis/round-2/commentary/editorial-audit.md) remains open.
