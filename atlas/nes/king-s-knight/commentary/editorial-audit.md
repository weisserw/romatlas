# Editorial acceptance on pass-001b

Reviewed the [redirect findings](../analysis/redirect/r1-review/review.md) on the unchanged partition and retained prior review credit. All 400 regions have source locations, physical unit slices and descriptive summaries. The source retains its original line references through these edits.

* [Shot handling](source/game.asm#L2685) uses a shotOffset alias. The [second hit](source/game.asm#L6470) hides sprite two and writes to firstBudget. Only the gameplay effect remains open.
* [Target dispatch](source/game.asm#L5394) uses the incremented type after masking. The ten sorted progress lists agree with their parallel positions and types. Target types 100 through 104 and the embedded zero type fit five split entries. All 34 actor selectors fit the eleven sprite handlers. The artificial return addresses and shared BIT operand remain explicit.
* [Stage data](source/game.asm#L8600) describes terminators and event fields. History indices descend while displayed columns increase. The ten compressed stream bounds remain as checked in [round one](../analysis/commentary1.md).
* Reviewed symbol definitions for address suffixes. PatternBank0 through PatternBank3 use physical CHR bank numbers. No address-derived definitions found. The [limitations](uncertainties.md) retain the unclaimed ending bytes, uncertain caller and untested gameplay interpretations.

See [audit result](audit.json) for the mechanical inventory and fresh rebuild, separate from this editorial judgment.
