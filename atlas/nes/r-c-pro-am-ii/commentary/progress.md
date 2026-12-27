# Commentary • round 2 handoff

Both baseline files changed from d14271b7 to aa395cfb. Preserved [round 1](../analysis/round-1/commentary/) before preparing pass-002. Compared every physical interval, prior scaffold metadata, generated assembly, image and layout. Only the 26-byte interval at $1030F–10328 changed classification. Retained the verified work for matching ranges, remapped source lines and reviewed the change with its dependencies.

Checked all 1,302 boundaries, binary spans, unit coverage for code, data and text, source locations, routine openings, symbol definitions and instruction operands across eight windows. [Review](review.json) includes 1,880 units and 1,039 distinct code entries. Covered 25,531 instructions, 220 data regions, two text regions, 16 padding regions and 19 explained unknowns. No readable-source backlog. Classification remains 262,141 of 262,160 bytes. Final editorial audit pending.

[SelectFrameTransfer](source/game.asm#L17177) now connects the saved shape to the descending copy and fixed upload. Explained [plane gaps, recovery aliases and overlapping records](source/game.asm#L17611), [composite pointers](source/game.asm#L28253), [RecoveryFrames](source/game.asm#L29612), [SelectEventShape and turning math](source/game.asm#L29715). See [remaining uncertainties](uncertainties.md) including the mode 2 correction.

[Fresh verification](verification.json) rebuilt byte-identically against input SHA-256 8b09b892d0623c223072a09a293de5d61d5a70e8fb4b6acddcf11c51b15598b6. Refreshed the [reading copy](reading-after.asm). No changes to map, state or reachability. No new toolkit issue.

## Final editorial acceptance • pass-002

Reused the reviewed inventory and checked all nineteen isolated bytes against the [first](../analysis/redirect/r1-contracts/review.md) and [second redirect](../analysis/redirect/r2-driver/review.md). Updated the [event dispatch](source/game.asm#L5284), piece and driver contacts, template, recovery and guide notes to reflect tested bounds. No entry or layout distinguishes the remaining alternatives. Classification stays incomplete at 262,141 of 262,160 bytes.

Corrected [standings](source/game.asm#L20246) to three four-byte tile columns and two four-byte PPU address planes. Recorded the two structures separately within the existing interval. Also corrected [car resources](source/game.asm#L19727), [payout words and labels](source/game.asm#L19976), [flashing nametable rows and patch destinations](source/game.asm#L20147) and palette color selection. Checked binary spans and preserved existing source line references. No deferred editorial work.

[Audit](audit.json) passed with 1,302 reviewed intervals and 1,881 reviewed units. The [fresh rebuild](verification.json) matched input byte for byte and the [reading copy](reading-after.asm) was refreshed. No phase-1 changes.
