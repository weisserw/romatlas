# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The code uses several overlapping arrays, especially in title, scene, sound and object scratch. Names generally describe one prominent consumer. A caller may reuse the byte for another operation. Contact, sequence, motion, reward, pause and player meanings are mechanical interpretations of consumers. The exact object identities, most sound IDs, the role of individual motion components and many command and timer meanings remain uncertain. Letter suffixes separate fields and paths where no stronger interpretation was established. The source uses physical bank numbers in comments and directory row and word indices in handler names. A shared list need not have a unique selector. Copied instructions do not establish an active caller.

Generic blocks retain their physical payload after inspecting nearby instruction boundaries, indexed reads, direct targets, dispatch contracts, repetitive record shapes and the pass-002 gap analysis. Tile and offset blocks, some large sound sequences, the packed beginning of the fixed bank and individual CHR artwork still lack full schemas. Only ordinary unsigned address arithmetic or independently supported bank selection justified replacing ROM operands. Raw targets in the copied tail or shared window remain dependent on caller context.

For redirect, retain the [original physical complement and hypotheses](../analysis/investigation.md). In particular compare selector list boundaries and stack contracts at the eleven single-byte gaps, including the byte between the title sequences and the following code at file $18778. Check instruction alignment of the candidate at 07.C3BC before using it for 06.B00B. At file $1BE7E–$1BE7F compare the tail alignment against bank 21 and the preceding record extent. The two-byte match does not imply a complete instruction. The commentary assigns none of these bytes a new role.

The encounter response clearly uses borrow from a shared subtraction, but the quantity’s interpretation as health remains tentative. Cast records identify a field by its destination and optional offsets by their consumer. Unread bytes may serve other paths. Loop and directory names sometimes reflect a distinguishing predicate or selector instead of an unknown game term. Reused storage can have different local names across banks.

## Round 2

The [boundary review](../analysis/redirect/r01-boundaries/review.md) resolves the two-byte fragment as generic data in pass-003. Its use in bank 13 remains unknown. The eleven single-byte questions remain open. The debug frame index can run past the classified bytes into instructions. The independent frame comparison diverges even before that point. Neither the intended lookup length nor the viewer’s caller is established. The two later mask sequences resemble the four title inputs but the four pointers only select the first four. The role of the second set of signed scroll pairs is also unclear.
