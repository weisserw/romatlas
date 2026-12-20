# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

A busy NMI maps PRG 12 and 13, then calls the second window at its first service position. See source/game.asm lines 22076–22091 and 12586. Check the identity loops and the direct target at file 0x1A013–0x1A015 against the channel update in bank 13. This may support resolving the three bytes as a jump. The source keeps the physical range unknown.

Compare the manufactured stack frames at EnterObjectHandler and CallCommonObjectCode with the skipped bytes at 0x10065 and 0x1B36E. The apparent pull at 0x173E2 lacks a verified incoming stack. The six isolated return encodings in banks 9 and 13 remain ambiguous as recorded in analysis/progress.md. Inspect adjacent handler ends and alternate entries before changing any of these claims.

Area packages contain directory words, grids and smaller packed fields. A directory base and a nearby indexed read do not establish all the field boundaries. The same limitation applies to animation, audio and mixed lookup blocks. Used the phase-one reference checks and inspected consumer code for the directory, movement, rendering and stream records. Gameplay names for actor variants and challenge states remain tentative. No implied reachability for static paths. Scene work buffers, overlapping object arrays and temporary pairs can take different roles by mode.
