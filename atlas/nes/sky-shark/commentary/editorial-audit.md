# Final editorial review · pass-002

Reused the round 2 inventory and checked every source location against the edited listing. All anchors retain their original lines. The first audit found invalid units. All 44 missing names were inline bank selectors. Each now uses its CALL_ operand after comparison with the recorded service and physical byte. Removed duplicate bank-call comments while retaining the dispatcher explanation and per-site context.

The symbol audit passed. A separate scan of numeric memory operands found only explicit MMC1 write offsets relative to named registers. These preserve the original bus addresses. Checked packed entry points against command bytes and named nine reward and destruction offsets. Frame strides, register offsets and literal stream values remain where they describe the encoding.

Checked destruction dispatch, frame lookup, slot search, flight restoration and the isolated triple against the [redirect findings](../analysis/redirect/r2-contracts/results.md). The [type table](source/game.asm#L4824) allows for positive health on the type $0C path. [Failed allocation](source/game.asm#L6669) leaves the pointer in the token stream, with a possible out-of-range frame lookup. [Interpretation limits](uncertainties.md) distinguish these static outcomes from observed play. No new classification or execution claim.

The corrected [audit](audit.json) passed for 741 regions and 912 units. It rebuilt all 196624 bytes identically and refreshed [reading-after.asm](reading-after.asm). A separate binary comparison with input/game.nes also passed. No pending editorial ranges.
