# Pass 003 editorial review

Reused [pass 002](../analysis/round-2/commentary/editorial-audit.md) after matching the physical regions, evidence and execution views and checking the generated assembly delta. All old operands and data references retain their physical dependencies. Reviewed [four exceptions](uncertainties.md) against adjacent exits, jump targets and table bounds. Each has its own location label. No execution view was added.

The inventory check matched every unit to a source label, line and physical start and checked contiguous lengths. Scanned for raw address operands and long instruction sequences. The longest is the [unrolled thirty-byte PPU transfer](source/game.asm#L18532). Its three-instruction groups advance X once per staged tile. The remaining checks included direction selection, contact windows, runner exits and ground catch comparisons.

[Ground pickup](source/game.asm#L22879) records ownership before choosing a pose. [MeasurePlayDifference](source/game.asm#L29383) returns one on equality, two for a positive difference and three on borrow. At [ClassifyCatchPose](source/game.asm#L22953) the first comparison subtracts ball X from defender X plus four. Only a smaller ball X reaches the second cut. Matching that cut requires the addition of twelve to wrap past the word boundary while the first addition does not. Each column uses Y to select the pose consumed by [DrawCatch](source/game.asm#L23104).

Reused the four center symbols across runner comparisons. At [BaseFromRegion](source/game.asm#L28103) and the [other copy](source/game.asm#L20086), equality clears the negative flag and takes BPL before BEQ. For ordinary track codes the returned interval therefore includes its lower bound. No remaining editorial ranges.
