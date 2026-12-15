# Commentary uncertainties · pass-004

The [manual exception](../analysis/d4/handoff.md) covers file $3C140, fixed PRG bank 30 at CPU $C130. The frame loop jumps back without returning and RequestReset starts at $C131. The [prior review](../analysis/redirect/r3-detached/review.md) found no independent entry or data consumer that distinguishes a detached RTS from a literal. The local label Unresolved03C140 marks only the boundary. No execution view or label was added to the map.

The [prior uncertainties](../analysis/round-3/commentary/uncertainties.md) about independent callers of the two duplicate exits and [earlier questions](../analysis/round-2/commentary/uncertainties.md) about resource gaps, prefixes, monitor hardware, scripts, actors, sounds and story details still apply.
