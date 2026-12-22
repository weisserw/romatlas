# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

C1-gap — Redirect question at file $3A44..$3A45, CPU $BA34..$BA35 in fixed [0,1,2,3]. Check the two unconditional exits before the slot decrement and possible indirect entries against other EA placements. Could the pair be classified simply as skipped spacer bytes without inferring a patch or original layout?

See [the comparison loop](source/game.asm#L6463), [the pair](source/game.asm#L6495) and [the common tail](source/game.asm#L6503). The structural question is limited to these two bytes. The nearby executed-path NOP alone cannot decide their role.

Other limits concern semantics. The role names for bosses and effects follow their floor, motion, dispatch and collision logic. Exact art identities, per-sample boundaries, the effect of every mix of sound requests and the caller of AlternateRetreat remain uncertain. The vector word at CPU $FFFE points into sound constants. It does not establish another interrupt entry. No new structural claim follows.
