# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Physical ranges below are hex, half-open. Mapper page p gives slots [2p, 2p+1, 14, 15]. No classification changes made.

- 8000–8009 and BFF0–C010 are possible copies. Compare service targets and the page-six StaggerActor split at the fixed boundary. StreamActorTiles explicitly queues 22 tiles from page two CPU $BE80 (physical BE90), so that consumer ends exactly at BFF0. Separate duplicated values from the partial routine.
- F724–F7BF matches a fixed-page loader fragment. Check the effect of SelectBank on its continuation independently of whether the instructions were duplicated.
- 18DF3–18DF5 falls between PrepareEdgePose and TurnAtEdge. Check for an offset into the preceding flags or a shifted index into the adjacent pose logic. The two small values could also be an instruction prefix.
- 1C32E follows an unconditional jump to ShowStruggle. Compare duplicated RTS epilogues and alternate entries in analogous restraint handlers.
- Other meanings remain tentative. Motion descriptions refer to screen geometry and control flow. Exact identities of moves, actor types, effects and isolated short data tails remain open. Some lookups have a nominal base before the first entry, particularly one-based type tables. The final flight pose can reach into the following code. The apparent projectile slot search loops on an occupied slot with an unusual limit test. Check actual X and carry on a busy final-room shot before assuming a fixed pool size.
