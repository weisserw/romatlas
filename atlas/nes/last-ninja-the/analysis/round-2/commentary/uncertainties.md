# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* PRG 10, [0x15EB8,0x15EBC), $BEA8 with [14,10,*,15]. See game.asm lines 973, 1316, 1332 and 10487. AppendProgressDigit just stored a tile to PasswordCells,X and returned. The next four bytes could set up X/Y for PasswordCells at $018B, one byte beyond the $018A last-index byte actually passed by QueuePasswordStrip. QueueText requires the length-prefixed form. The following uniform bytes provide no call. Compare other address materializations for code that consumes payload alone, and the evidence for the truncated stores at PartialStateStores. Preserve ambiguity unless the code/data distinction is supported.
* Bank 13 has a confirmed dual role. SeedRankings reads $BBC8,X for X from 99 to 1. Thus $BBC9 through $BC2B contribute the nine initial rows, with the high-bit terminator supplied by the opcode at InsertRanking. See game.asm lines 7283–7305. Code is still the primary interpretation of that last byte.
* Names for pose variants and room interactions reflect the effects and tests here. The exact moves, item names, original author intent and natural availability of special entry paths are uncertain. Some generic tile packet boundaries, clipped motifs and unused-looking constants have no demonstrated individual consumer. CHR grouping follows physical storage, and a visible pattern requires mapper context. Local room and inventory flags share the same array.
