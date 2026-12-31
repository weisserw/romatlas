# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* The physical complement in [progress](../analysis/progress.md) totals 27 bytes. See game.asm lines 326, 3512, 4990, 8493, 9585, 10308, 10416, 14618, 20400 and 23791. A return encoding alone leaves spare epilogue and stray byte alternatives open. The fixed tail overlaps an apparent copy boundary. The earlier fragment follows a complete piece list. The [pass handoff](../analysis/pass1/handoff.md) records independent comparisons.
* Scene, actor and flight mode names describe the observed tests and arithmetic. Precise story meaning, the identity of many kinds and intended use of every script, art group and phase remain uncertain. Indexed CPU labels identify operand bases. Some selectors may begin above zero or share storage. An operand base does not establish a table extent.
* Single- and double-byte aliases refer to the same RAM in different modes. In particular, the primary pose timer uses different storage from the main actor timers. The flight effect pool shares space with persistent cell keys. Temporary aliases are local descriptions, not ownership across calls.
* Sample length words describe stored payload spans. The playback loop tests the running count before emitting the next byte and also advances that count on a slice break. The exact audible duration and original encoder are unresolved. Some CHR pages and bank tails hold development residue. Identifying a layout does not establish that every element is reached.
