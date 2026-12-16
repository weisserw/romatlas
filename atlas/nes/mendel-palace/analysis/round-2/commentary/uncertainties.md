# Round 2 · remaining questions

[Redirect 1](../analysis/redirect/r1/handoff.md) resolved the earlier panel domain and room sharing questions. No decoded room stream selects PRG 3 BD1F. A trap could still be intentional even though its continuation corrupts the active stream cursor. Neither that interpretation nor a separate entry at BD20 is established. The four isolated $60 bytes still lack evidence distinguishing a callable return from a remnant. The excluded PRG 4 scene word establishes a local null handler only. Check any newly supported indirect origins against the exact execution bank before revising those boundaries.

The $0F at $D3 has no known meaning. The $3C at $15C44 fits a displaced mask operand, with no claim about edit history. The staff roll and final page were reached with artificial actor state. A natural victory route is unproven.

In PRG 5 the 203 short records access the next two actor types at +6 and +7. The set of +6 values includes 32. LocatePackedPalette computes $9F38 + 13*A, so selector 15 starts at $9FFB and a full read crosses into PRG 4 under ReadRoomFields. A later natural room trace could check which of these cross-window reads occur and whether the resulting colors survive actor setup. Do not extend the PRG 5 palette table across the bank boundary.

[Prior limits](../analysis/round-1/commentary/uncertainties.md) on actor identities, shared scratch, pose and audio units and mixed asset layouts remain. Static record extents do not demonstrate reachability.
