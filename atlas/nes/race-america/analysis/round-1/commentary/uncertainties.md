# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001b

Physical intervals below are inclusive. Retain all six baseline gaps until structural review.

| File bytes | Source location | Reading and limitation |
|---|---|---|
| $1124 | game.asm:3218 | Extra return after the text reader. Two explicit exits already return different carry results. No separate entry established. |
| $ACDD–$ACE1 | game.asm:10078 | InitDrag (8387) passes the CPU pointer $ACCD on [4,5,14,15] to ConfigureObjects. The five reads yield a frame base, CHR selector and OAM limits. Direct data lead. |
| $180CC | game.asm:19288 | A return between an unconditional jump and EffectVectors. A distinct caller or data role is unclear. |
| $18211–$18215 | game.asm:19475 | The possible compare, zero-distance branch and return do not establish an entry. Check nearby audio vector variants before adopting a stub interpretation. |
| $182EF | game.asm:19660 | EnvelopeLevel can skip the maximum-volume load with a BIT prefix. Carry set enters the observed load in the shared operand. See NES-001. |
| $1F54C–$1F550 | game.asm:24322 | PrepareMenuObjects (24287) passes fixed $F53C to ConfigureObjects. Same five-byte contract as the drag descriptor. |

ConfigureObjects (21886) uses A/X low/high and Y offsets zero through four. Compare RoadObjects and ShowcaseObjects. In the sound page [12,13,14,15], EffectVectors (19293) also targets VolumeTail (19630) as a possible return while a neighboring handler indexes the same byte as a volume step. DutyOverlap (19891) has a second modulation entry at the first operand byte. These questions affect the choice of primary structural representation. The source records the current map. See [leads](../analysis/leads.json).

Several scene and sprite resources have confirmed lookup bases but unresolved internal partitions. The pattern, timing and sequence notes describe the consumers without asserting exact display timing, all legal selectors, original resource names or exhaustive natural reachability. Shared RAM also carries short-lived values in other states. Button combinations, special names, rank outcomes and collision thresholds are static readings where the gameplay record does not document a test.
