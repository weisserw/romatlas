# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-002

The previous [questions](../analysis/round-1/commentary/uncertainties.md) about encounter arrays, movement and audio now have static layouts. See [R2 review](../analysis/r2-review.md) and [the ledger](../analysis/redirect/r1/ledger.json). Command selector bounds and exact meanings of many battle and event fields remain uncertain. RAM overlays and cartridge RAM execution retain the prior caveats. Several fixed-window callers retain literal low-window operands where the effective bank varies.

Nine spans remain open. See the hold entries in the ledger for offsets. Compare service slots with independent incoming calls to adjacent RTS instructions, especially around physical $3D21A and $3D684. For the lone EA at $1E016, a supported entry or timing dependency could distinguish spacing from a NOP. An arbitrary forced PC would not establish intended use. BRK execution is artificial and the jump to ScrollReturn assumes PRG 29. No natural progression claim.
