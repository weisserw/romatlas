# Editorial review · pass-001

Reviewed the [source](source/game.asm), [aliases](source/symbols.inc) and [inventory](review.json) against the unchanged pass-001 map and [terminal redirect evidence](../analysis/redirect/r1-boundaries/review.md). The baseline, frozen state, current map and current state share SHA-256 8a6127ee01b7a52bd5161321edfb4a1916d24460c8f4b5de32995a5443b6dc0b. Retained the initial full-source review. The closing checks focused on cross-bank dispatch, shared RAM, indexing limits and revised evidence.

* The actor interface starts at the seven jumps, and the 77 handler words select the RAM jump operand. The first bank byte still lacks a distinct entry or a matching resource descriptor. Both branches of the fade-in routine bypass the isolated 60, whose status remains uncertain. Both source notes retain the unclassified bytes.
* In the [flight paths](source/game.asm#L7626), the separate jump and Up input edges, controller lock, fuel drain and Down cancellation agree with the artificial hangar trials. The jump samples A at index five. A fuel pickup caps at 160 while recorded play can initialize 200. The gauge counts one extra step for any nonempty tank.
* Corrected the shared OAM cursor units, retry choice and transfer-directory aliases. Named hit bits, sprite-zero detection, resource limits, jump indices and the temporary placement bound. Checked that the twenty-byte horizontal scroll list ends immediately before the leftward movement code. The source explains what area index twenty would read without claiming it was observed.
* Retained symbolic branch and memory operands, split dispatch lists, hardware aliases and data-format notes. Short inventory fragments are retained where execution provenance splits a routine. Source references now skip blank lines. Timing values, displacements and short arithmetic literals remain numeric where their local use is clear.

No pending editorial ranges. [Remaining uncertainties](uncertainties.md) concern exact identities, data semantics and the two unresolved physical bytes. The editorial gate measures source readiness separately from structural coverage.

The [final audit](audit.json) passed all 1,039 entries and 1,349 unit records. It rebuilt the original bytes with SHA-256 af9cc1eec0cc7f05979228f58ea8866715fe7267604143518aab41e5d96bf6f7 and refreshed [reading-after.asm](reading-after.asm).
