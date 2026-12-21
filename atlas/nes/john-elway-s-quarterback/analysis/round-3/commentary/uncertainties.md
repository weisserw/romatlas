# Commentary uncertainties

[Pass 002](../analysis/r2handoff.md) resolves the earlier title questions.
The alternate [OAM setup](source/game.asm#L2647) is supported statically.
Its actual use remains unknown.

At [file $726F](source/game.asm#L11261), fixed PRG [0,1,2,3], the forward
loop jumps to sprite cleanup and the reverse path starts one byte later.
The comparison with the sorted loops found no separate entry here.
A detached return and a residual byte remain possible. Revisit S01 with
new entry or placement evidence. No new structural question arose.

Tune identities, tactical motives for several coverage states and one
[player record byte](source/game.asm#L7911) remain unclear. Handler names
describe behavior without implying every path has been observed.
