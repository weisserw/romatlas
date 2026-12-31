# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## C1-SERVER • redirect question

Check the tail after PartnerTriples in pair four, CPU $9A19–$9A55 inclusive, file [$11A29,$11A66), banks [8,9,14,15]. The first 24 bytes at $9A01 hold the eight triples used by PartnerPoint. The following 61 bytes in the current data interval appear to be a separate selector. With X a player index and a valid Server, the apparent routine halves X bit one into a team index. It chooses offset zero, eight or sixteen according to server depth thresholds 88 and 56, adds four on team two, and copies four bytes from $9A56+Y to the chosen-position scratch before RTS. The next 24 bytes are six matching high-first X and depth pairs ending exactly before PositionPlayer. Their depths are 104, 72 and 40. A caller is unconfirmed.

Reproduce locally with python3 analysis/d1/decode.py 8 9a19 1f and compare all six pointer offsets with file [$11A66,$11A7E). Check the prior triple indices and following code boundary independently. Review the structural split under evidence-policy.md even if there is no live caller. Keep the current checkpoint and source roles frozen until redirect and disassembly review.

## C1-AUXILIARY • redirect question

The end of ActionParameters in the same pair contains another possible static routine. Check file [$1229B,$122B6), CPU $A28B–$A2A5 with banks [8,9,14,15]. The eight words at $A23B start eight consecutive eight-byte choice rows at $A24B through $A28A, consistent with the two groups of four in ChooseActionVariant. Next comes a balanced save of X and Y, indexing by X plus seven, storing the original X with bit seven set at $0394 plus the new index, storing $27 at $90 plus that index and restoring both registers before RTS. The long zero run starts immediately afterward. This combination warrants checking the current data boundary. Decode with python3 analysis/d1/decode.py 9 a28b 13 and test the two directory levels and stack balance. A live caller and exact array interpretation are unknown.

## Other limits

AlternateCollision and AlternateRebound in pair six use consistent rectangle tests, but the apparent calls to $FF80 and $FF83 enter operand bytes. No ordinary service names or executable target claims were inferred there. Some phase tables have self references, nulls or guard loops. Inputs selecting those entries are unproved. The apparently bypassed intro text dispatch, separate input variants and several player paths may be unused. These are mechanical descriptions only.

Reviewed direct references, prior structural notes, table stride and downstream consumers. Audio track boundaries, all screen and sprite ownership, some action parameters and the intended use of zero runs remain unresolved. Contact, court role and pose names reflect the observed field use and static calculations. Some RAM locations change role between menu, NMI and rally. This review did not test peripheral compatibility or replay a new route.
