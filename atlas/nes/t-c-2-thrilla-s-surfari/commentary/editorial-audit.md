# Final editorial review of pass-002

Accepted the current classified source on the unchanged [baseline](baseline.json). Reused the [round-two review](progress.md) and inspected the affected data paths, neighboring routines, symbol definitions, shared formats and source references. The [inventory](review.json) contains 1,094 reviewed entries and 1,447 reviewed units.

* Each of the 21 actor command blocks now gives the selector or branch entry once. Nearby prose explains the behavior, including [map-dependent animation](source/game.asm#L7102), [shared exits](source/game.asm#L7378) and [child launch choices](source/game.asm#L7692). Cross-checked shared entries against the action triples. Kept the [type 20 list alias](source/game.asm#L7375) separate from command decoding.
* Removed operand restatements for self-explanatory tokens. Kept field order on compound records and made varying wait bounds explicit against [ScriptWait](source/game.asm#L4844). Consolidated the [action list format](source/game.asm#L7036) and [CHR layout](source/game.asm#L20413) at their first occurrences.
* Reviewed numeric symbol components in assembly and includes. They distinguish data groups, tile banks, divisors and row lengths. No address suffixes found. Remapped source references and rechecked the affected examples in the refreshed reading copy.

The edit preserved the non-comment assembly. [Audit](audit.json) passed and [fresh verification](verification.json) matched the original ROM byte-for-byte. The [eight unknown intervals](uncertainties.md) remain explained and unclassified. No outstanding editorial repair or implied additional execution coverage.
