# Commentary uncertainties · round 3

Physical file offsets include the iNES header. See [round 1 questions](../analysis/round-1/commentary/uncertainties.md) for history and [pass-002 tests](../analysis/pass2/review.md) for the four accepted fragments. No independent entry is known for the three redundant returns or the isolated travel store. The road rollback returns before the store.

## Manual fallback at the monitor target

[Pass-003](../analysis/handoffs/round-3-disassembly.md) assigns generic Data solely under the batch exception. Meaning and structural role remain open.

At [$1FD90–91](source/game.asm#L18289), fixed slots 14/15, the menu and TestMonitorEntry jump to CPU $FD80. RLA there would consume the first opcode of the aligned setup and reach BRK with a zero vector. The two bytes also interrupt the largely zero prelude at that exact target. The [entry and patch review](../analysis/redirect/r1-contracts/review.md) found no specific bootstrap write. A functioning monitor would require writable upper storage. The [terminal review](../analysis/redirect/r2-prefix/review.md) confirmed A=0 on both jumps and found no supported overlap, patch, palette field or additive sum that explains the pair at this boundary. No further test is pending. Reopen if an independent entry convention, overlay or field format comes to light.

## Evidence limits

Correction to round 1 — [fixed $E77A](source/game.asm#L15440) is a static BIT. The [observed jump](source/game.asm#L15344) enters its operand at $E77B as LDA #0. Both paths join at the OnStripe store. The map assigns one physical owner. See [investigation](../analysis/investigation.md).

Exact gauge meanings, rival layer bits, alternate entries, unused price or time fields and random variant records remain partly inferred. Named access bases in mixed graphics and script blocks do not imply uniform packing throughout their tails. [Existing scenarios](../analysis/scenarios.json) distinguish ordinary input from edited states. No new gameplay runs.
