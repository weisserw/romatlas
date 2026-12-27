# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 handoff

Reviewed the full current [source](source/game.asm) in both AxROM windows. All 500 [inventory entries](review.json) have source lines and summaries. There are 455 distinct units represented by 677 fragments across evidence boundaries. This covers 16,705 code bytes, 48,843 classified non-code bytes and both explained gaps. No classified source deferred. The final editorial audit remains pending.

Follow BuildScrollRow and RaceFrame for stack-page buffering, RecordCourseAward for two-bit placements and the 24-course wrap, TestCourseContacts for six-byte records, and ResumeTileScript for the graphics window's four plane modes. Controller, car arrays, sound state, mode values, vectors and callback tables have symbolic references. [Open interpretations and redirect checks](uncertainties.md) include file $33C–$33E and $48FB.

Edited batches and the [fresh handoff verification](verification.json) rebuilt byte-identically against SHA-256 39ee89848bd54f4220fb90643938d64702eb4bddeb1b58752c0b0e8a0aa8c407. Refreshed [reading copy](reading-after.asm). Frozen and upstream map and state hashes still agree. No new execution or structural annotations. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
