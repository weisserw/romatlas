# Commentary uncertainties • pass-002

* D1-RTS remains open at physical [0FF9,0FFA), fixed PRG CPU $8FE9. UnresolvedBoundary lies beyond the copied seed and before NMI. The [callback investigation](../analysis/redirect/r1/review.md) found no independent entry or matching structure. An RTS would work as a callback, but residual data fits too. Further tests need a distinct reference or layout.
* The [pause replay](../analysis/redirect/r1/review.md) confirms specialMode changes from 1 to $FF on B and back to 1 on Select. The wider intent of this mode is unclear. Static indexing can continue beyond the four masks. The replay does not establish every possible continuation.
* Individual song endings, unused flow pattern bytes, bits grouped between flow timing and speed logic and some initialization latches remain uncertain. Mechanical descriptions of the alternate stack exit, isolated scroll routines and delay do not imply natural use. See [prior review](../analysis/round-1/commentary/uncertainties.md).

C1-DECIMAL resolved in pass-002. ForceUnitsDigit branches to BeginDigit, which clears the counter before CountDigit.
