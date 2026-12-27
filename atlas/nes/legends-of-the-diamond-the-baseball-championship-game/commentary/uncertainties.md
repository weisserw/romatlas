# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect questions

* File $11847 is outside both adjacent lookups in bank eight. $117D4 masks the game clock to one bit after two shifts before indexing $B82E,Y. $11665 starts Y at six and decrements through zero for $B830,Y. Together they cover exactly $1183E through $11846. Check independent references or a detached handler contract for the following $60 before $11848.
* Compare the pairs of unconditional jumps at $117CB and $1187D (preceding three bytes) and split dispatch words ending before $CF3C and $D65B. Test whether any alternative selector can land on those single bytes or whether an independent routine boundary convention fits. At $CD1D test the prior display record's endpoint separately.
* Inspect the other nine separator bytes after exits for independent indirect calls or a recurring inter-routine fill convention. An aligned legal RTS alone is inconclusive.

RAM symbols describe the common use or an indexed field position. In particular, RecordPtr and PayloadPtr also hold low-byte arguments, arithmetic pairs and temporary displacements. Sprite memory doubles as score and video scratch. Frame handlers can use the same bytes differently. Names for the two scoring sides identify parity only. Motion axes and the purpose of individual scene, roster and effect fields remain partly inferred.

Data review draws on the pass-001 pattern and reference checks in analysis/investigation.md and the bank-local operand scan in analysis/r1notes.py. Source notes distinguish bounded indexed lookups, inline operands, tile planes and structure inferred from the larger bank. Generic intervals retain the limits on their schemas. Presentation stage names, table consumers outside visible paths and detached entry use remain open. The repeated aliases of ApplyPatternBanks have the same destination and distinct physical locations.

## Round 1 disposition

[Redirect findings](../analysis/redirect/r1-boundaries/review.md) close the three proposed checks without changing the map. Both queue lists stop at their own $FF, the bounded bank and position lookups exclude the next byte, and neither dispatch consumes a single trailing byte. Shared exits and repeated separators still leave an unused return and noncode plausible. No new entry or reader was established. The terminal message and field play were reached with edited state. The reset jump after the final fade is a static reading, without a claimed reset-vector fetch.
