# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- Physical $03DE2 in PRG 1 at $BDD2 remains unclassified. PossibleReturn follows an unconditional transfer and precedes a separate actor update. A one-byte return-only callback and an isolated data byte both fit. Check split or biased handler references under PRG 0/1. See analysis/investigation.md and analysis/d1/flow.tsv.
- Physical $1C208 through $1C20A in PRG 14 at $C1F8 through $C1FA remain unclassified. PossibleDelay lies between a jump to the NMI epilogue and the actual IRQ entry. The vector bypasses all three bytes. Check for alternate timing entries and compare the vector placement and adjacent fill. A delay path has no demonstrated caller.
- Actor names describe behavior, not identities. The auxiliary word can hold animation pointers, depth or motion. Parent slots, keys, phases, palette shadows and story variables also change role. Shared software conventions were inferred from readers and writers. The source names the expected target of switchable-window calls in fixed code where there is a matching contract. This does not assert that every path enters with those windows.
- Dispatch entries include holes. In particular, far selectors thirteen and fifteen and audio slots encoded as $500C are not evidence for additional code. Noise effect alternation appears to advance a different stream. This behavior is preserved and its intended use remains uncertain.
- Generic tile and record blocks, retained text fragments, individual CHR uses, record boundaries within larger data groups, and exact script selection remain partly unresolved. The display skip metadata and local command sequences provide structural lengths, not proof that every item is displayed in normal play. See analysis/gameplay.md for the distinction between patched and ordinary visits.
