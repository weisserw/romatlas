# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · questions for redirect

* Inspect the [seven physical gaps](../analysis/investigation.md) against the neighboring branch labels. In particular PRG 3 B9C8 excludes source nibbles 5 and F, then complements and doubles before the BAFF word lookup. Inspect nibble 4 (index 11) and the alternate byte command F8 (BB07 index 7), both of which would resolve to BD1F. Check whether either occurs in a valid panel stream. BRK through C068 would return at BD21 with the indirect JSR still on the stack. Test that continuation independently of a possible BD20 entry.
* B865 in PRG 3 reads a flagged word at room offset four, masks its high byte with $9F and chooses PRG 9 or 11 for the $8000 window. The latter can alias the same physical bytes as a PRG 11 $A000 handler view. Check actual stream bounds before treating any alias as independent data. PRG 4 ADE6 reads offsets six and seven even below room 203, where the stride is only six. Test sharing across adjacent records.
* PRG 15 FFB0 returns early below scene four, otherwise resumes PRG 10 at BC35. Check the jumps and overlapping entry possibilities separately for BC34. A clean return does not imply ownership of the intervening byte.

## Editorial limits

The actor names follow type and state selectors. Enemy identities, all pose meanings, exact audio parameter units, and the full organization of mixed graphics, sample and sequence blocks remain uncertain. Absolute indexed operands sometimes start before the first applicable entry, especially for directions 1/2/4/8. A name for a CPU window leaves the mapped bank unresolved unless the caller or a local switch supplies it. Scratch bytes have several meanings. A common field name is not evidence that the meaning persists across calls.

Physical provenance and canonical execution views remain in the baseline. The condition and dataflow descriptions use static comparisons and role inference, including helper-assisted review of the full instruction stream. A table word in the commentary does not establish that every value can be selected. Artificial gameplay traces establish no natural route by themselves.
