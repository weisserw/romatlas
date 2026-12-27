# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

RAM aliases describe local uses. Scene scratch storage overlaps, so infer lifetime from the active routine. Actor, equipment and animation names describe apparent roles. Exact artwork, object identities, and many scene IDs remain uncertain. Generic records were checked against references, indexed loads, neighboring handlers, repeated patterns and the prior gap inspection. Pointer pairs, display packet layouts and map strides establish local uses without determining all mixed-table boundaries. CHR is kept as planar tile pages without guessing the exact image depicted by each tile.

Residual code may have lost the beginning of a routine or its intended destination. No active caller is implied for such code, the second-controller probe or the isolated setup helpers. See analysis/investigation.md for the seven physical gaps and bounded comparisons. The approach Boolean test at CPU $939D returns before the pair at file $93CB. Check both return paths and the duplicated pair at $53CB against the next shot check before interpreting that fragment.

The ten-byte names at file $4268 are compared by the loss handler. Their effect follows the static branches and has not been replayed here. The phase-one display-string rationale needs refinement while preserving the text classification.
