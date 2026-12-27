# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 002 current-source review complete

The [map](baseline.json) and [state](phase1-state.json) changed together. Preserved [all prior commentary](../analysis/round-1/commentary/) before fresh preparation. Compared the frozen assembly and [pass evidence](../analysis/disassembly-02.md). The changes cover seven bytes, splitting one previous gap. [Carry script](carry2.py) is a historical pass-specific record. It checked unchanged bounds, phase evidence and views against the old inventory, then updated affected records and source references. Preserve the edited source directly.

Reviewed [assembly](source/game.asm) spans 24,226 code bytes and 106,846 classified non-code bytes including the header. No classified work deferred. The [inventory](review.json) covers all 131,088 bytes with 194 reviewed regions and 575 units, including 16 unknown bytes across 11 gaps. Checked contiguous coverage, location references, instruction operands and bank context. Unit CPU views now refer to the unit start.

BreakAfterReadback, BreakNoConnection and OtherPoolFull explain static stop paths and the RAM transfer. Corrected WalkLine's failure note. FirstNamePositions begins the 50-tile perimeter. RelativeMask selects shadow addition. Clarified effect fields, timer carry, name controls and the limits of patched gameplay observations. [Open meanings and residuals](uncertainties.md) carry into redirect. No new structural lead.

An intermediate symbol substitution also matched a caption and failed assembly. Narrowed it to the button definition. [Fresh verification](verification.json) rebuilt byte-identically with SHA-256 56558cff75153028bb3b723df006e6a571ac3b158f39262a2c8d5cb3915f0cf8. Refreshed [reading copy](reading-after.asm). Editorial audit reserved for final acceptance. 21 GiB free, scratch absent.

## Pass 002 final editorial acceptance

[Audit](audit.json) passed for 194 regions and 575 units. The fresh rebuild matched the original byte for byte and refreshed the [reading copy](reading-after.asm). Verified unit coverage and code label locations. The numbered reset labels distinguish physical pages. Updated packet aliases in ClearDynamicTile and UpdateTimerBar, row coordinates in both sprite directories and numeric input references in the score and status displays. Clarified row growth, demo cancellation and timer updates. No readability work deferred.

[Round 2 evidence](../analysis/redirect/r2/review.md) narrows packet dispatch and pitch access without resolving the [remaining gaps](uncertainties.md). Classification remains incomplete with 16 unknown bytes in 11 ranges. No map changes or new leads.
