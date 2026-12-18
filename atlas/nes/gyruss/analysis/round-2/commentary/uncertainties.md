# Commentary uncertainties • pass-002

The [previous twin lookup question](../analysis/round-1/commentary/uncertainties.md) is resolved by the [pass-002 producer and entry checks](../analysis/investigation.md#pass-002). [TwinTurnOffsets](source/game.asm#L11235) is data. The supported turret path always installs side one or zero. The late encounter probe used artificial progression.

The [terminator entry](source/game.asm#L2456), [active-kind scan](source/game.asm#L5703) and [channel skip](source/game.asm#L11877) have no confirmed independent callers. Their mechanics and caller assumptions are documented in place. [Redirect checks](../analysis/redirect/r1-twin/handoff.md) found no competing data interpretation.

The [layout pool](source/game.asm#L11695) has 236 bounded records. Shared pointers do not establish exclusive group lengths or which stages use every frame. Shared voice phrases and returns likewise leave individual music boundaries unclear. The $FF runs [after the title](source/game.asm#L11755) and [after the pause cue](source/game.asm#L11776) have no known reader. The two departure bytes initialized to three, some per-kind slot values and the cartridge trailer fields retain uncertain purposes. No new structural conflict remains open.
