# Round 3 commentary handoff

Current-source readability complete for pass-003. [Review](../../commentary/review.json) covers 2,435 regions and 3,092 units across 68,960 code bytes, 193,186 non-code bytes including the header and 14 unknown bytes in 12 locally explained gaps. [Verified](../../commentary/verified-round3.json) byte-identical, [reading copy](../../commentary/reading-after.asm) refreshed. Preserved [round 2](../round-2/commentary/). No classified backlog, map changes or toolkit issues. Editorial acceptance pending.

[Listing](../../commentary/source/game.asm) separates the flag, return and vectors on all sixteen pages. See line 47576 for the fixed return, 20141 and 27679 for inferred ship and tank returns, 27668 for distance planes. Both bytes must pass independent threshold checks. Named the lookahead one page beyond current distance. Repaired truncated rider field branches throughout, including separate clears for one slot and a pair at 1462 and 1623.

[Limitations](../../commentary/uncertainties.md) and [coverage](../coverage3.txt). No new structural lead. Direct invocation of the scene returns is unconfirmed. Castle initialization alignment remains a plausible alternative at physical $1801F. Prior [scene review](../redirect/r2-scene/review.md) refers to round 2 source.
