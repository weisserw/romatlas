# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round one

The [pass-001 evidence](../analysis/d1/evidence.md) and [overlap list](../analysis/d1/overlaps.json) remain the structural record. Both unknowns use low-window physical banks [0,1,14,15]. Keep these questions open for redirect.

* Physical $176F–1771 at CPU $975F, [game.asm line 3364](source/game.asm#L3364). BurstDone restores control to the caller. The three bytes before BounceActor encode a jump to FastMotion under this view. The named actor table links BurstActor and BounceActor directly and points the former's contact entry at NoBurstContact. Compare the candidate tail with FastMotion's slot and stack requirements, the two explicit calls in DoubleStep and other movement tails. Consider a remnant of an earlier transfer independently of a natural caller.
* Physical $3AF4–3AF6 at CPU $BAE4, [line 7747](source/game.asm#L7747). The earlier loop ends after filling the 64-byte active and staged palette buffer. The extra branch would enter on its decrement. Compare the duplicated suffix with other repeated bank tails and the adjacent same-offset CHR match. Test the prefix independently of the exact match beginning three bytes later.

Slot roles and pose names describe behavior. They need not match the original character names or imply that a route was reached naturally. ActorGround, ActorTimer, Strength and Partner have type-specific meanings, including projectile ownership, countdowns and movement offsets. Full OAM wrap discards a return pair in the sprite builder. The stack contract of that exception is unclear. Effects and music share state, including a pulse override byte. Exact timbre and intended synchronization were not tested. Calls through the receiving display and expansion register accesses lack an established destination device.

The mixed layout, piece, pattern, staff and sound regions retain local binary references. Their broad formats and visible consumer paths are documented. Interior object boundaries and actual display of every pattern or text fragment remain open. The independent reference and pattern inspection from [pass 001](../analysis/d1/classify.py) was reused for these judgments.
