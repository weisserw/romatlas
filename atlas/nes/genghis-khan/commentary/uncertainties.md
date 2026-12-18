# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* The VM encoding, frame layout and control targets are grounded in the native handlers. Player status categories, challenge selection, event options, command eligibility and tactical strategy names are best static interpretations from record use, messages and call sites. Some RAM words serve more than one mode. Exact campaign rules and output timing remain uncertain. Artificial ending replay did not establish a natural route.
* The service at [CopyAcrossRamBanks](source/game.asm#L63312) selects the CHR register and stages bytes through internal RAM. The save and load scripts add its checksums and compare a signature. This describes the intended transaction. The relevant board wiring and persistent save behavior are unverified.
* The [tactics header](source/game.asm#L44602) has a zero destination. The 173 bridge call sites use subordinate scripts in [10,11,30,31] from [8,9,30,31]. Neither a zero slot nor a valid callback proves the full module's ordinary reachability. The redirect identified three further pointer producers joining two shared tails. The calling contracts are static. Several deployments were exercised artificially, with no exhaustive runtime selection claim.
* Checked the indexed package, scene and score directories, pattern and palette consumers, nearby strings, repeated records, masks and padding. The large mixed pools retain local binary slices where exact resource divisions are unknown. In particular the [tile packages](source/game.asm#L58653), [scene commands](source/game.asm#L60057) and [score streams](source/game.asm#L61524) are now separated at tested directory and command boundaries. Score parts can share storage. The exact end of the last stream and packing of the other resources remain uncertain. No unsupported graphics or instrument boundaries were assigned. No evidence requires reclassifying these ranges as native code.

## Final review

The [redirect](../analysis/redirect/r1-review/review.md) demonstrated natural surrender and artificial tactical and credit displays. These establish different levels of reachability. The final credit call consumes its own score wait before a self-jump, with no demonstrated restart. Reaching that display through the prepared call does not establish a complete victory route. The scene loader copies seven frame words even when only a shorter prefix contains pointers used by its script. The source labels the referenced entries and preserves adjacent bytes in their own structures.
