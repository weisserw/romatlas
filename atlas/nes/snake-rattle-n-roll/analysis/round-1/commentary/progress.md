# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current-source review finished

The verified [buildable assembly](source/game.asm) and [refreshed reading copy](reading-after.asm) cover all 715 code and 101 data regions. The [inventory](review.json) also records notes on six unknown spans. It tracks 576 distinct units in 1,096 region fragments with physical starts, contexts and source locations. The separate editorial gate remains pending.

The PRG review followed the four fixed 8 KiB positions through scene transitions, camera projection, strip generation and stack drains, player history and segment links, object and audio dispatch, contact, status and composite drawing. Branch labels distinguish tests and exits. RAM names separate aliases such as segment ordinals, movement fractions, scale load and boss state. All 17 transfer records are covered. Fifteen include RAM program listings at their load addresses, with the two data-only pages explained as sprite layouts and item records. The physical map still treats the CHR storage as Data. Screen pages overlap, and the upper CHR slot determines the tail of two copies.

[Verification](verification.json) rebuilt byte-identically after the last tally cue notes. The source SHA-256 begins 6c19f92b3c0c23b4. The reading copy was refreshed after verification. The early source build had a name collision between the decimal RAM total and the award table, resolved with ScoreDigits and AwardDigits. The [redirect note](uncertainties.md) documents C1-score and the remaining boundaries. No classified range is deferred. Identity of individual effects and hazards, full song extents and fine tile assignments remain partly uncertain.

Local work files track the pass-001 physical layout only. Preserve source and inventory as the authoritative reviewed copy when carrying edits forward. The helper applies positional edits for this first baseline and must not be replayed over a later source.
