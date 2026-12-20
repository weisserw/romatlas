# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001b

Shared fields change use between menus, map processing, the encounter and audio. Names describe the documented use in context. Type numbers, sprite images, equipment bits, effect timers and area handlers describe mechanics. Specific enemy identities and narrative purposes remain uncertain. Screen-space motion in bank one has a different direction convention from world movement. Carry values and shared exits matter. The placement and slope interpretations follow pointer strides, bounds and arithmetic. They do not prove every possible record or natural selector. In bank five the page lookup changes Y before the ObjectY read. Keep that actual index when porting.

The source preserves indexed bases and contiguous binary ranges, including heterogeneous graphics, map and sequence fields. The [pass-one survey](../analysis/investigation.md) checked for embedded code, consumer references and recognizable repetition. Individual boundaries within large composites and contents of unreferenced fields remain uncertain. Phase-one observations include patched scenarios. No additional execution claims.

Redirect should inspect the fourteen explained unknown regions in review.json. Test whether replicated non-main $FFE3 tails have a template role under the mapper-store contract. Check the triple stride and indexing of the palette immediately before $B145, including the possibility of another color rather than RTS. Compare the isolated return, jump and carry-return candidates against neighboring selector, flag and fallthrough contracts. Check the physical complement and candidate list in analysis/progress.md and investigation.md. No structural map changes in this phase.
