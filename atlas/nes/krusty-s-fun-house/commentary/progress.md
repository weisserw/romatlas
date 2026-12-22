# Pass 004 commentary complete

Preserved [prior commentary](../analysis/round-3/commentary/) before preparing the new baseline. [Reconciliation](../analysis/p4/reconcile.py) checked physical spans, unchanged region evidence and views, layout, image and generated assembly. The baseline added only four Manual markers. All 949 reviewed units retain their source names and locations. All 569 continuation records still fit their parent spans. No unit overlaps a changed byte.

Reviewed the four new Data regions against [the transfer checks](../analysis/redirect/r3/handoff.md). Updated [game.asm](source/game.asm) around lines 6466, 10356, 14369 and 22474. The patrol paths share a return and the door branch skips the isolated byte. Neither fact determines whether $60 is a spare RTS or separator. Kept all four unnamed and retained [other unresolved meanings](uncertainties.md).

All 1,377 regions reviewed. No deferred ranges. [Verification](verification.json) matched all 393,232 bytes and the [reading copy](reading-after.asm) was refreshed. The [final editorial audit](editorial-audit.md) passed. The fresh rebuild matched all bytes and the reading copy includes all four notes.
