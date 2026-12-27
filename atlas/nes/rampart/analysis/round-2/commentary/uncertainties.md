# Round 2 | pass-002

[Round 1](../analysis/round-1/commentary/uncertainties.md) still applies to overlapping plane roles, the extra territory index, pause counters, untested alternate paths and stream boundaries. [Ending screens](../analysis/redirect/r1/ledger.md) were sampled through a simulated call. The sinking route to the second story is a static reading of UpdateShip and RunBattle.

The accepted jumps and queue return have no newly established callers. The BRK and following restore do not establish a working interrupt path. A direct return from BRK would skip the first pull. Seven isolated RTS encodings remain ambiguous, including the byte between SuspendForDirectVideo and ResumeAfterInit. The other three unknown bytes belong to an observed store split across PRG14 and PRG13 that the toolkit cannot represent. See [NES-1](../analysis/toolkit-issues.md) and [C1-returns and C1-split](../analysis/leads.json).
