# Final editorial review for pass 002

The 289 regions match the current map. All 819 reviewed units partition their
regions with no gaps, and every unit location resolves to its own label.
Carried forward sound reviews from round 1 and checked changed boundaries and
dependencies against the [structural handoff](../analysis/pass2.md).
Inspected named branch destinations, address-like suffixes, numeric memory
operands and explanations in the station search, preset loader, construction
and trade routines. The station mask is separate from the four positions.
Nine PPU lists precede the game records. Sample lengths describe nominal
storage, including a final byte skipped by playback.

The [second redirect](../analysis/redirect/r2-contracts/handoff.md) resolves
the biased scoring base. Two nonzero counts in group one select the first
two bytes after the handler words. The last mortgage penalty shares strategy
zero's threshold. The assembly explains nibble packing, penalties and cash.
Replaced split numeric pointers with symbols for amount arithmetic, debt and
editor callbacks, sprite directories and video lists where targets are known.
Debt callbacks through the jump slots use the low alias of the high-window
stub bank. Checked the unpacked decimal 255 subtracted by the cash loop.

[Remaining uncertainties](uncertainties.md) concern meaning and natural use.
No pending editorial ranges. [Machine audit](audit.json) records inventory
and rebuild checks. [Reading copy](reading-after.asm) reflects the same source.
