Pass-002. R1 held 27679 EA and 174871/183950 RTS without local targets, R2 commentary identifies synthetic return. Test a more specific inference for each.
* Compare other stacked immediate destinations and alignment, and inspect the actual continuation for an operand dependency distinguishing a NOP from a skipped pad.
* Reconstruct kind 74 ordering including shared handlers and compare internal case exits against the double return. A repeated unused exit at the same semantic boundary could distinguish a routine terminator from arbitrary padding.
* Decode sprite transfer and preceding argument arithmetic at CE7E including backwards/inclusive use. Compare tail calls with same draw helper, embedded frame groups and alternative RTS exits.
* Cross-check exact complement and accepted examples including code with no direct callers, plus unresolved scene and stream paths. Stop if templates lack discriminating structure, inputs are unrelated or forced tests would assume the entry.
