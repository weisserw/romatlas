# Commentary progress

## Round 2, pass 002

Full current-source review complete. The changed map and state both have SHA256 50fb3e90d43836031a13c12a097cd75dfa22714ae1db58b6fb17cc82f728477e. Preserved the entire previous phase in [round 1](../analysis/round-1/commentary/progress.md) before preparing the new baseline. Carried the earlier physical ranges, names and useful prose with a new inventory and checked all 1,929 previously classified ranges against their prior evidence. The 469 former unknowns were superseded by pass 002 evidence.

Reviewed 3,085 regions comprising 1,854 code, 1,226 data and five text regions. The 2,942 reviewed units include splits at scaffold boundaries. [Coverage check](../analysis/review2check.py) found exactly 54,459 code bytes covered, no gaps or spill. No classified readability ranges deferred. Structural classification is 100% per [pass 002](../analysis/progress.md). Execution remains partial.

See [game.asm](source/game.asm) for BuildCourseTiles and DispatchNeighborMask at lines 8363 and 8587, corrected SaveRoundRecord and RestoreRoundRecord at 9968 and 10079, RunRewardCallback at 12430, LaunchShot at 28427, ResolveMotionVector at 29377, VectorAngle at 30193 and ExpandToMemory at 36766. Replaced ambiguous branch continuations, named inline records and handler words, and separated shared RAM roles for statistics arithmetic, projection, object scripts and shot dynamics. Analysis helpers comment2.py and its inputs belong to this pass only. Do not replay them over subsequent work.

[Fresh verification](verification.json) returned byte_identical true for ROM 1c77b81ca2741ed0efbd5e11cdb8736e62888f6abe5e630206732578b4e3eb3c and source ade8e22a60c70f8427384c1bb075a7660278652b96f1115bfc041db912aae9d3. Refreshed [reading copy](reading-after.asm). Next phase is redirect. No new structural contradiction found. [Remaining interpretations](uncertainties.md) do not block handoff. Editorial acceptance remains pending.

## Final editorial acceptance, pass 002

[Editorial review](editorial-audit.md) complete after redirect 002. [Audit](audit.json) passed for 3,085 regions and 2,942 units. All 54,459 code bytes covered. No deferred readability ranges. Fresh [verification](verification.json) was byte-identical for source SHA256 d7df9631c8334e2a685601f7cc219a19e39290ccc72934d43ff789dce982eb3b. [Reading copy](reading-after.asm) refreshed. [Uncertainties](uncertainties.md) remain separate from structural coverage.

Current [source](source/game.asm) locations supersede earlier line references. BuildCourseTiles 8403, DispatchNeighborMask 8627, SaveRoundRecord 10016, RestoreRoundRecord 10127, RunRewardCallback 12509, CommitEditedName 13713, RunTitleSplit 16417, InitAwardSequence 20313, AddMeterStep 28544, LaunchShot 28603, ResolveMotionVector 29555, VectorAngle 30391, ExpandToMemory 37037.
