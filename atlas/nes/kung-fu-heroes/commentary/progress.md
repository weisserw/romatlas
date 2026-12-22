# Round 1 commentary handoff

The pass-001 map and frozen state cover 65,552 bytes with no unknown ranges. Commentary reviewed all 98 regions, including 8,352 instructions and all non-code resources. The 600 reviewed units divide into 482 code units and 118 data units. No deferred ranges. This initial handoff preceded redirect and final acceptance.

The local source now names actor and mode vectors, player records, motion fields, tile and collision lookups, screen queues, CNROM reads and the APU voices. Examples include DispatchObject, MoveByDistance, StepCellPath, MergeAttribute, ReadPatternBlock and StepVoice. The listing explains return-address dispatch, nonlocal exits, reused scratch and the distinction between PRG and CHR. See [uncertainties](uncertainties.md) for remaining interpretation and reachability questions.

The [fresh rebuild](verification.json) matched the original ROM byte for byte. The [reading copy](reading-after.asm) was refreshed after verification. The frozen baseline and portable map remain unchanged. This is source readability review only. No gameplay completion or hardware compatibility claim follows.


## Final acceptance after redirect

The structural map and frozen baseline remained unchanged. The [redirect findings](../analysis/redirect/r1/findings.md) support the timed bonus and warp names, PRG field rows, phase and schedule tables, CHR bank two subdivisions and the comparison and chain limits recorded in [uncertainties](uncertainties.md). No classified ranges remain pending.

The [editorial review](editorial-audit.md) and [final audit](audit.json) passed across all 98 regions and 622 units, including 482 code units and 140 data units. A separate fresh [byte comparison](verification.json) also passed. The final [reading copy](reading-after.asm) reflects source SHA-256 `275eaf9bbb769c0eed8bed470dba36a55f7f90124229ebb7fae344ea7ceadafd`. Treat this local source as authoritative. The initial pass helpers under analysis predate these refinements and should not be replayed over the reviewed source.
