# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 redirect questions

* C1-Stack · file $1F553–1F577, fixed CPU $F543–F567. The [ledger](../analysis/investigation.md) describes stack code but [current map](../maps/current.json) has a single Static Data interval. Reconcile the contradiction before acceptance. Compare the exact register lifetimes with ReadInlinePointer ($E844). Stack X is overwritten by five and decremented to zero, Y stays one throughout the pushes and the stores index with zero. An incomplete or defective code remnant seems plausible even though a normal JSR contract appears broken. Test static fragment versus non-code with the paired reads, split arithmetic, loop boundary and exact return. Do not infer natural use.
* P1-RTS · file $19F09 and $1C018. Test the repeated return and the byte after the latch sequence separately for alternate entry or a supported wider data pattern. The jump after the former targets its predecessor. No table end beyond eight latch values follows from the mapper alone.
* P1-Tail · file $1EFFB–1EFFE and $1F00F. Inspect DiskMissingService and the display call in DiskWarmStart. ReadDisplayCommand returns on any negative leading byte. Thus a pointer to $EFFF can designate a complete one-byte empty stream even with the following page replaced. Compare the second call and other stream heads. The four immediate-load bytes require a separate continuation argument.

### Source anchors and interpretation limits

[Fire check](source/game.asm#L8960), [latch boundary](source/game.asm#L11940), [display command](source/game.asm#L16273), [disk service and tail](source/game.asm#L17402), [empty stream candidate](source/game.asm#L17419), [stack fragment](source/game.asm#L18204). On the normal display entry, ReadInlinePointer loads the two bytes at $EF4F as low and high into the pointer at $00. ReadDisplayCommand checks sign before looking for any operands. That contract is independent of the absent disk hardware. Test the agreement of both inline boundaries, the PPU latch reset, stack adjustment and exact return destination before relying on it.

Other open meanings concern semantics. [LoadMusicLane](source/game.asm#L957) feeds a carry into the low byte again. [PlaceReversingFlyer](source/game.asm#L5251) indexes the update code and [CoreIntervals](source/game.asm#L10656) can index into the following instruction. [TickWaveFlyer](source/game.asm#L6213) indexes through low-page scratch. [TickSatellite](source/game.asm#L10854) loads A before an indirect read indexed by the incoming Y. These descriptions preserve the actual operations. Exact song divisions, stage resource interiors, the original disk-service targets and the names of enemies and temporary rooms remain uncertain. Actor names describe mechanics inferred from the state machines. No new reachability claim follows.
