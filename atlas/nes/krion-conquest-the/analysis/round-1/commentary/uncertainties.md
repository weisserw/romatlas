# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect questions

* Correct a likely false fallthrough in PRG 8, CPU $BA8E–$BA93, file [72350,72356). In [TestOpening](source/game.asm#L4139), Y starts at zero and advances by two until six. The two indexed comparisons read three interval pairs (16–40, 64–88, 112–136). BNE then BEQ at $BA8A and $BA8C exhaust both Z outcomes. [Paths](../analysis/r1/paths.json) attributes the BPL and RTI at [72350,72353) solely to that impossible fallthrough. Recheck incoming edges and split away the instruction view before annotating the full six bytes as bounds. The final three are currently unknown.
* In PRG 5 [DispatchInline](source/game.asm#L2019) uses the stacked return plus one plus twice A. Inspect table ranges following the calls in SelectRoundGoal, RunTimedScene and PRG 11 TestSceneDeadline with lower bank five selected. Derive the phase domains first. These words are direct targets, unlike the biased RTS tables in PRG 13 [DispatchEntity](source/game.asm#L8034) and DispatchMotion.
* PRG 12 handler calls through $A021 reach PRG 13 [ScrollEntity](source/game.asm#L8410) when the fixed RunEntities mapping applies. This leaf changes X position and returns without mapper writes. Follow the recovered continuations in that pair to delimit shape records and identify entity types. Other code using $0600 can have different layouts.
* PRG 6 [SelectLayout](source/game.asm#L2449) and fixed [ReadColumnPair](source/game.asm#L14352) give the section pointers and a 15-byte column stride. Track actual upper-window selections and the high nibble limits in each screen descriptor. Exact compressed layout extents and unused rows remain open.
* The bank-five calls to $A068 and $B1CF still lack resolved source here. Verify the upper mapping and targets. The sound command list, intro templates, individual CHR uses and full effect identities are only partly known. Field names describe local use. Artificial scenario coverage does not establish normal selection.
