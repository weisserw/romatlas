# Commentary uncertainties

D2 resolved C1-gap as generic data at file $3A44–45 in PRG 1. [Both branches](source/game.asm#L6463) jump to the same decrement, skipping the pair. No supported alternate entry was found in [R1](../analysis/redirect/r1/review.md). The original purpose remains unclear. Revisit if an independent entry emerges.

Other limits concern semantics. The role names for bosses and effects follow their floor, motion, dispatch and collision logic. Exact art identities, per-sample boundaries, the effect of every mix of sound requests and the caller of AlternateRetreat remain uncertain. The vector word at CPU $FFFE points into sound constants. It does not establish another interrupt entry. No new structural claim follows.
