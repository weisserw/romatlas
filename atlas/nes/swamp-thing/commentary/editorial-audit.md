# Pass 002 editorial review

The map and state match both frozen copies (eeac49cc…). Reused the [round reviews](progress.md) across 37,013 code and 225,130 data bytes. No classified source deferred. The [14 unknown intervals](uncertainties.md) have individual notes based on the [redirect findings](../analysis/redirect/r2/report.md). Their 17 bytes remain unclassified.

Checked definitions and suffixes in the reading copy. Numeric parts identify selector depth, event row or list, and CHR group. No address-derived name or stale alias found. Reviewed the longer comment gaps including the [selector ladders](source/game.asm#L16382), [sound command words](source/game.asm#L19620) and [unrolled text upload](source/game.asm#L29757). Their surrounding notes explain the shared operations. Kept these compact.

- [Start](source/game.asm#L17965) replaces the [scene cursor](source/game.asm#L26155). Marked [QueueSplitCard](source/game.asm#L17934) as word 34 of 48, 68 bytes into the sequence. The dispatcher reads that word before advancing.
- [DrainMapQueue](source/game.asm#L24319) gives strips priority. The row decoder tests the terminator before interpreting the vertical bit and streams each counted run. Clarified [carry](source/game.asm#L24469) for [NMI](source/game.asm#L21888). A tile strip alone permits palette and text updates. A row or attribute upload defers them.
- [Modulation](source/game.asm#L20681) enters BIT or the overlapping LDY path. Both preserve six control bits and index the same eight masks after different shifts. [Award dispatch](source/game.asm#L26987) pushes a predecessor, so the four bytes before CountPickup remain ambiguous. Replaced repeated boundary comments with local evidence and updated matching summaries.

No instruction, operand, layout or symbol changes. The [audit](audit.json) covers the inventory and rebuild. Editorial acceptance is separate from structural completion.
