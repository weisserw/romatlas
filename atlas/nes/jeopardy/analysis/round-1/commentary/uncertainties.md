# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- [RepeatDirections through CheckRelease](source/game.asm#L2072) on page zero [0,1,2,3]. The branch to the return just before [the six-byte gap](source/game.asm#L2106) and the two branches to its far side bypass the entire fragment. The return at physical 0x0FFB and possible constant setter at [0x0FFC,0x1001) have separate evidentiary needs. Check indirect dispatch and indexed accesses to $75, including the distinction between general clearing and specific field use. A search limited to direct callers already came up empty in pass-001.
- Category width scans use zero-page comparisons at $9339/$933D and $9B46/$9B4A despite literal separator checks when printing. Retain those actual operands. Whether the discrepancy is intentional is unclear.
- Character poses, sound identities and the intended interpretation of every response-marker combination remain tentative. Table consumers and branch effects are clearer than the original design intent. Fixed output windows do not establish compressed stream boundaries.
