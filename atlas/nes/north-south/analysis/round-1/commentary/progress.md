# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Baseline prepared and verified. Draft routine and field glossaries and grouped instruction inspection under analysis/c1. Entire source pending integration. See uncertainties.md for the singleton boundary.

## Round 1 handoff

Completed current-source commentary against pass-001b. All 1,328 entries have line references and reviewed summaries, including 933 code ranges, 378 data ranges, 16 pattern pages and the explained unknown byte. The 1,925 unit records include split spans of 1,164 named code entries. Code unit lengths cover every classified instruction range. The editorial audit remains pending.

The local source uses paired-bank handlers, symbolic inline word lists, RAM and hardware aliases, controller masks and scene constants. TrainPollFighterOutcome at line 913 distinguishes the two exit bits. DriverAimAtMarkedUnit at line 15815 separates side-specific alignment. FortPositionToCell at line 25447 corrects the encounter identification in this copy. See uncertainties.md for the remaining structural question, confidence limits and relevant addresses.

A first link exposed relocated table labels, then a register alias for frame counter writes produced a one-byte mismatch. Corrected the table origins and the shared port address. Fresh final verification passed byte-identically (analysis/c1/final-verification.json in the workspace). Refreshed reading-after.asm. Source location bounds, code span lengths and numeric control targets checked. No classified ranges deferred. Structural coverage is still 262,159 of 262,160 bytes. The local analysis/c1 scripts are first-pass construction aids only. Preserve this source on future edits.
