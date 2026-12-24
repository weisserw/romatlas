# Pass-002 editorial acceptance

The [final audit](audit.json) passed for 62 regions and 274 reviewed units over [0,24592). The [inventory](review.json) retains physical ranges, entry locations and fixed NROM views. Rechecked source locations, symbolic references, shared entries and grouped data. No pending source gaps. The [rebuild](verification.json) matched the complete input and the [reading copy](reading-after.asm) is current.

[Audio-map-01](../analysis/leads.json) is verified. The [session exit](source/game.asm#L2673) clears sound work, and the [decay entries](source/game.asm#L7705) subtract one thirty-second or one sixteenth rounded down. The latter keeps the current timer in Y for output. The [music streams](source/game.asm#L8428) record conditional read bounds.

The [redirect check](../analysis/redirect/r2-a/results.log) found a second use of the [pulse two levels](source/game.asm#L7575). [ReloadFirstLength](source/game.asm#L8327) indexes by the full count. In the uninterrupted menu simulation from cleared state, pitch $08 at tick 1008 leaves count 34 intact. Pulse one reads $90 at physical 14739 before pulse two stops both voices that tick. The two 18-byte runs retain their zero boundaries. This is a static playback result. [Optional paths and unknown meanings](uncertainties.md) remain qualified.
