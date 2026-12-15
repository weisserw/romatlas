# Round 3 questions and corrections

The [pass-003 review](../analysis/r3/review.md) resolves the previous INY, menu and tile seams and corrects the audio evidence. [ReadDisplacedSound](source/game.asm#L12609) reaches aligned targets but its jump bypasses the push required by the later pull. A caller supplying a matching stack layout would clarify whether it can run normally. No entry is claimed for the newly separated fragments. Earlier [limitations](../analysis/round-3/commentary/uncertainties.md) on scene calls, shared storage and game meanings still apply.

For the remaining NOPs and possible return stubs, seek a transfer or an alignment rule that distinguishes execution from residue. At file $1E9F8 compare independent store-and-return endings before treating $4015 as an operand. The nearby audio stores lack that ending. See [residual evidence](../analysis/r3/review.md) and [NES-001](../analysis/toolkit-issues.md) for the split instruction at $1000F and $1C010. No new structural finding.

The [terminal review](../analysis/redirect/r03-contracts/review.md) tested the transfer and store comparisons above. No matching contract resolved the remaining bytes. [Editorial acceptance](editorial-audit.md) retained all nine intervals.
