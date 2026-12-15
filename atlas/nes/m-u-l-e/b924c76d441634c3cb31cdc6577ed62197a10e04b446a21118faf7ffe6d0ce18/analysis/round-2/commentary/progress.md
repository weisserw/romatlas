# Round 2 commentary

Current-source readability is complete for [pass-002-classified](../maps/pass-002-classified.json), SHA-256 ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. The frozen map and state match the checkpoint. The entire [prior commentary](../analysis/round-1/commentary/) was preserved before preparation. The two frozen assembly files differ only at file $149C4 and $18B4B–D. All other physical ranges, kinds and phase-1 records matched. Prior explanations and review credit were carried by range and the source locations recalculated.

[PriceToRowFromHighIndex](source/game.asm#L5213) aligns an odd index before the quote subtraction. [StoreFieldInputLock](source/game.asm#L12971) updates the visitor gate before notice handling. Both are static entries. The [founder display](source/game.asm#L17803) now explains the observed stall and text overread. [PollWithPause](source/game.asm#L23432) describes edge handling and the correct boundary before PollControllers. Input masks, grade masks, resource bank choices and visitor lock constants now use names in the affected code. See [remaining uncertainties](uncertainties.md).

The [inventory check](../analysis/round2/check_commentary.py) matched the physical locations of all 917 reviewed regions and 1,059 units, all code origins, instruction mnemonics and code-unit spans. The source contains 16,966 instructions and 2,214 labels including the header. It covers 36,843 code bytes, 94,242 other classified bytes and three explained unknown bytes. No classified ranges are deferred. Editorial acceptance remains pending.

Both the integrated batch and [fresh handoff verification](verification.json) rebuilt byte-identically against ROM SHA-256 b924c76d441634c3cb31cdc6577ed62197a10e04b446a21118faf7ffe6d0ce18. The maintained game.asm SHA-256 is b6e812d8bff0a956967e3c5a56fb3d2d12cb2d09988f1b880ce69506a94b63c3. The [reading copy](reading-after.asm) was refreshed after verification. No final audit was run.

## Final acceptance after redirect 002

The [editorial review](editorial-audit.md) supersedes the pre-audit source digest and pending status above. It corrects one loop count, identifies species checks and separates both difficulty rows. The [final audit](audit.json) accepted all 917 regions and 1,061 units, verified the ROM byte-identically and refreshed the [reading copy](reading-after.asm). Source SHA-256 b93e35afd7f08cd7e9123db4c0cd7f5954beaebb43ccb651642f9facfc4a58fb. No editorial work remains. Three physical bytes retain their unknown classification.
