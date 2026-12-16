# Commentary uncertainties — Round 002

The complete prior record remains at `analysis/round-002/commentary-prior-accepted/uncertainties.md`. These updates supersede affected hypotheses without discarding their history.

## Resolved prior structural questions

R1-COM-ACAC: file $01ACBC..$01ACBF, bank 13 CPU $ACAC, effective [12,13,14,15], is the three-byte action row $01/$04/$02. Selector 0..2 excludes all zero outcomes, so BNE at $ACAA cannot fall into it. Former Static ORA inference was corrected to Data by disassembly; commentary removes the obsolete instruction name and explains the row. See `source/game.asm` label `AlternateSimultaneousActions`, current map regions 8231 and the third-byte annotation, and `analysis/round-002/review-checks.json` / `analysis/redirect/r001-a/extra-data.json`. No observed fetch/natural reachability claim.

R1-COM-9B14: the apparent parameter self-read was a biased-base misunderstanding. Kind 7..12 indexes CPU $9B14+kind, hence $9B1B..$9B20 (file $019B2B..$019B31), not the instruction at file $019B24. Six bytes $72/$72/$6D/$50/$77/$90 are now classified Data with exact bounded consumer evidence in `analysis/redirect/r001-a/extra-data.json` and current region 11257. Source uses `AlternateOpponentParametersBiasedCpu` and explains the offset domain. The Code remains Static; this is not runtime coverage.

## R2-COM-CINEMATIC-HELPER — supported call into raw body

Bank 5 CPU $B86C, file $00B87C, effective [4,5,14,15], is called at file $00B876 / CPU $B866 after the four-pose animation phase wraps. The raw boundary is $00B87C..$00B89E. Source `UnresolvedCinematicCycleHelperCpu` identifies the alias without classifying bytes. Inspect its body/stack and RAM/bank writes, then the caller's suffix contract; do not require natural scene selection for a structural proposal. Exact current caller view is in analysis/state.json; source `ApplyCinematicCyclePose` and the following boundary note give locations.

## R2-COM-ACTION-HELPER — class-dependent contact body

Bank 13 CPU $BA15, file $01BA25, effective [12,13,14,15], is called by the nonzero final-frame hold path at file $01B9DC / CPU $B9CC for actor classes with kind bits $60 nonzero. Source `UnresolvedTimedActionClassHelperCpu`; raw boundary $01BA25..$01BD02. The alternate class calls `TryPlayerAttackSelection`. Inspect the helper's return/carry and bank/write contracts; the current caller uses carry to select variant toggling versus common service. This is an actionable Static caller contract, not proof of the full body or natural reachability.

## R2-COM-SPAWN-DELAY — inherited map label reconciliation

File $01D360..$01D364, bank 14 CPU $D350, is Data. The inherited map label `SpawnColumnActorKinds` and its actor-kind prose conflict with the actual consumer at CPU $D301/file $01D311, effective [12,13,14,15]: `LDA $D350,Y` then `STA $AA,X`. Y is bounded 0..3; $AA is the activation countdown before state one requests sound and enters state two. Source calls it `SpawnRowActivationDelays` / `SpawnGridActivationDelaysCpu`, with the exact mechanics beside `SelectSpawnGridActivationDelay`. Redirect should reconcile annotation label/evidence wording while retaining the supported four-byte Data extent. Commentary made no map edit.

## Continuing semantic/frontier limits

R2-CALLEE-RETURN and R2-DATA-BOUNDARIES remain active: geometry BB8B/BD0E/AA2B, actor 8AA6/919B and fixed C6E4 return/bank contexts, plus descriptor extents. Existing structural lead history remains in analysis/leads.json and the disassembly handoff. Newly explained routines do not resolve every caller suffix. Scene identities, geometric units and complete indirect table extents remain tentative. Artificial final cinematic evidence does not prove natural boss defeat/victory; original cold/warm menu route remains separate. No current-source readability range is deferred for these unknown meanings.

## Current source locations

- ProbeSectionPlaneBand: [game.asm:4679](source/game.asm:4679)
- TransitionSupportRectangle: [game.asm:5260](source/game.asm:5260)
- UpdateVisibleStageOverlay: [game.asm:14171](source/game.asm:14171)
- SaveSelectedPlayerProgress: [game.asm:17558](source/game.asm:17558)
- AlternateSimultaneousActions: [game.asm:11461](source/game.asm:11461)
- ApplyCinematicCyclePose: [game.asm:1204](source/game.asm:1204)
- ResolveTimedActionContact: [game.asm:12046](source/game.asm:12046)
- SelectSpawnGridActivationDelay: [game.asm:14650](source/game.asm:14650)
- SpawnRowActivationDelays: [game.asm:14710](source/game.asm:14710)
