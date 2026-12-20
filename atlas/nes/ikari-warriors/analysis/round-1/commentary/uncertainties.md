# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 boundaries for redirect

Physical hex offsets include the header. All eleven bytes remain unknown. See [the earlier CFG and search notes](../analysis/investigation.md). The following observations concern static structure only.

* In effective slots [8,9,14,15], physical 1284C, 128CE, 12A7B and 12EC7 (game.asm lines 5807, 5890, 6120 and 6677) repeat the same five-byte context from three bytes before the boundary. Each SetInitializedFlag tail jump returns via its own RTS and the single $60 precedes a ProjectActor call. Compare parallel in-view checks and nearby initialization paths with an explicit busy-channel return, including whether any entry would take this extra return. Test a residual return against a padding or data hypothesis separately from actual execution.
* In the same slots compare physical 1353D and 13632–13635 (lines 7636 and 7768). After jumping to ProjectEnemyRound the second arc has bytes matching a jump to RetireEnemyRound and a trailing RTS. The first arc already has an independently targeted retirement jump before its single unknown $60. Check symmetry of the two signed arc loops, their exit conditions and corresponding player grenade paths. Consider the jump and final byte separately.
* In fixed slots [unknown,unknown,14,15], physical 1C8D8 and 1ECB4 (lines 10730 and 15441) are isolated $60 values. Check placement against the first table's masked eight-pair limits and the second table's two explicit base words. An extra return following an unconditional return and a spare byte following a data table may have different explanations. Neither role follows just from decoding.

## Meaning and format limits

The banked handlers share parameter fields. ActorState can denote hit count, route position, type to restore or a link. Several names describe behavior because a specific enemy identity is unclear. The same applies to the exact visible result of the final message. The two successive offset checks in TrackDisplacedTarget both compare X. They do not establish proximity on both axes.

The indexed table references, transfer setup, neighboring bytes and prior [gap checks](../analysis/p1/gaps.py) establish useful formats without settling every subtable. The even sequence at 12788 and signed runs at 1C5FD have no clear direct consumer. The isolated byte at 1CFBA is beyond the game-over transfer. Tile, map, stream and sprite data contain runs whose exact image, stream or fill boundaries remain uncertain. The source keeps these blocks intact.
