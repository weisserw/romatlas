# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

- DetachedActorReturn in PRG 1 preserves the even slot index. Nearby exits support the static reading. No call is known and actor kind 46 points to zero.
- BeforeIrqBytes in PRG 14 may fill space. The vector and split handlers bypass the three bytes. Alignment intent remains uncertain. See [the structural checks](../analysis/investigation.md#pass-002).
- Actor names describe behavior, not identities. The auxiliary word can hold animation pointers, depth or motion. Parent slots, keys, phases, palette shadows and story variables also change role. Shared software conventions were inferred from readers and writers. The source names the expected target of switchable-window calls in fixed code where there is a matching contract. This does not assert that every path enters with those windows.
- Dispatch entries include holes. In particular, far selectors thirteen and fifteen and audio slots encoded as $500C are not evidence for additional code. Noise effect alternation appears to advance a different stream. This behavior is preserved and its intended use remains uncertain.
- Generic tile and record blocks, retained text fragments, individual CHR uses, record boundaries within larger data groups, and exact script selection remain partly unresolved. The display skip metadata and local command sequences provide structural lengths, not proof that every item is displayed in normal play. See analysis/gameplay.md for the distinction between patched and ordinary visits.
