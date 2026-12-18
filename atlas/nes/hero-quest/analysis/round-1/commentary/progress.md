# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass-001

Reviewed all 521 inventory entries and 974 unit records, with 648 distinct named code units. Split records retain the enclosing routine and source location across evidence boundaries. The 369 code regions cover game and menu logic in PRG 0/1, audio and sprite construction in 4/5 and the fixed engine in 14/15. The header, all 150 classified non-code regions and both unknown boundaries are covered. No classified ranges deferred.

[Buildable listing](source/game.asm) and [symbols](source/symbols.inc) distinguish CPU aliases from physical data positions, object fields, RAM overlays, table columns and alternate LDA entries in 33 BIT operands. See the [shop debit](source/game.asm#L472), [sprite record reader](source/game.asm#L8744), [two-axis route attempts](source/game.asm#L14491), [packed text](source/game.asm#L16754) and [transparent plane merge](source/game.asm#L17383). Generic packed blocks retain observed pattern and boundary descriptions. [Uncertainties](uncertainties.md) carries the two open structural questions and semantic limits.

[Verification](verification.json) passed byte-identically after integration and again after the alias and detail edits. Original SHA-256 9d4bad3670bc20a5d6f128539795830247221fa5fc3fa668d1785f8a764d79ad. [Reading copy](reading-after.asm) refreshed after the last rebuild. [Review](review.json) retains its scaffold and pending final editorial gate. Working map and state match their frozen copies. The local analysis/editor materials record the first-round edit process and should not be rerun over subsequent edits.

## Final editorial acceptance · pass-001

The [editorial review](editorial-audit.md) corrected split ROM pointers, reused fields and packed text names. The official [audit](audit.json) passed for all 521 regions and 974 units, with editorial_audit and byte_identical both true. [Verification](verification.json) covers the same source hashes. The [reading copy](reading-after.asm) includes the updated constants. The two unknowns remain unclassified. The [held-button credits check](editorial-audit.md#credits-route-for-the-next-bounded-gameplay-check) is a new static gameplay finding awaiting separate confirmation.
