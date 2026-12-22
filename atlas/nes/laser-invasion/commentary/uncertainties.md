# Commentary uncertainties

[Previous questions](../analysis/round-2/commentary/uncertainties.md) C1–C3 received structural answers in [round two](../analysis/r2/handoff.md). No pending structural question identified.

- The mode three mission lists at physical $7A2 and $841, two pitch jumps and the paired wrapper point to PitchSplitLimits ($887). The limit readers establish the table. Execution through the table remains unexplained.
- The return bytes after bounded records and tail jumps are inferred retained exits. No independent entry implied. See the handoff for comparisons and weaker cases.
- The addends at $5710 and pacing group at $15A36 have uncertain runtime index bounds. The latter can be followed by a read at the first instruction byte.
- [Patched page-three test](../analysis/redirect/002/handoff.md) confirms $1FCE0 reaches ProbeAreaSlots at physical $72F2 in [13,3,14,15]. Flight callers may have another upper page. QueueMessage temporarily maps page four. The separate QueueMessageWithFollowup performs the second lookup in its caller’s restored window, whose identity is unresolved.
- Shared scratch names and array roles can vary by scene. Generic records preserve uncertainty about internal boundaries and uses.
