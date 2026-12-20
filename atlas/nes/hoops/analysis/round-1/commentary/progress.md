# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source review complete

Pass 001 baseline. [Source](source/game.asm), [reading copy](reading-after.asm), [review](review.json), [verification](verification.json), [redirect questions](uncertainties.md).

Reviewed 616 physical entries, including 475 code regions (20,489 bytes), 113 data regions (110,582 bytes), 16 CHR regions (131,072 bytes) and 12 explained gaps (17 bytes). All 604 classified entries have been covered. The 915 unit records include continuations across region boundaries. No deferred classified range. Editorial audit remains pending for final acceptance.

The review followed the paired bank calls, interrupt dispatch, actor arrays, movement and game states through the current code. FirstCourtStats and SecondCourtStats document the bank-relative player and strategy headers. QueueMetatile and UploadMetatile explain the producer and consumer. CommitVideo publishes the command last. ShootBall separates launch setup from arc correction. CreditPoint and CheckSeriesWin distinguish score and series limits. Labels use mechanical effects and descriptive shared fields. Only the two jumps into unresolved CPU $C0E1 retain a numeric direct address. See uncertainties for remaining structural work and tentative meanings.

Fresh commentary verify passed after correcting a branch operand changed during scratch alias refinement. SHA256 of rebuilt ROM matches unchanged input 2bfede2f7dbf4e357faca26a7db7bf2d82f98107a3780ceaa4b2a6ef40afc9b1. Source SHA256 d15373bac53cc5ff7f12fa26d3053e39412f71af899030f480af6bd7e3948128. Commentary read refreshed reading-after.asm afterward. Free space 24 GiB, scratch 1.2 MiB. Earlier draft scripts and scratch candidates are historical, not authoritative source or reusable edits.
