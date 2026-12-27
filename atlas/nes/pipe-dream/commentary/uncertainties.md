# Commentary uncertainties • pass-003

* D1-RTS remains unresolved. The user authorized generic Manual Data of unknown meaning only for decimal [[4089,1]], fixed PRG0 CPU $8FE9. UnresolvedBoundary marks this position in source. The [prior review](../analysis/redirect/r2/review.md) found the copy ends before this byte and NMI follows it. No independent entry, consumer or matching layout distinguishes residual data from an isolated RTS. No execution is inferred.
* The [pause replay](../analysis/redirect/r1/review.md) confirms specialMode changes from 1 to $FF on B and back to 1 on Select. The wider intent of this mode is unclear. Static indexing can continue beyond the four masks. The replay does not establish every possible continuation.
* Individual song endings, unused flow pattern bytes, bits grouped between flow timing and speed logic and some initialization latches remain uncertain. Mechanical descriptions of the alternate stack exit, isolated scroll routines and delay do not imply natural use. See [prior review](../analysis/round-1/commentary/uncertainties.md).

C1-DECIMAL resolved in pass-002. ForceUnitsDigit branches to BeginDigit, which clears the counter before CountDigit.
