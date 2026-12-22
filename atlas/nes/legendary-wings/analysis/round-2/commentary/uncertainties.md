# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

The [choice loop](source/game.asm#L5585) at file $182CF in physical slots [12,13,14,15] skips a single $60. WaitFrame returns to the backward jump. The Start branch goes directly to ConfirmChoice, which computes the carry result before returning. The [stage selector](source/game.asm#L6019) instead branches to [its RTS](source/game.asm#L6047). The two loops support a possible leftover return but differ at exactly the edge needed to establish a callable exit. Neither neighboring path supplies a return contract. No literal consumer established either. For redirect, check independent split low/high destinations or synthetic stack returns into CPU $82BF only where a producer can be traced to this bank. Replaying the choice loop cannot disambiguate it.

[Scene exit](source/game.asm#L1965) uses accent index six for type two. The [artificial test](../analysis/exit2.log) supports the three byte read across the code boundary. Intentional palette selection remains uncertain. [Dispatch analysis](../analysis/redirect/r1-dispatch/notes.md) supports the mechanical roles of handlers without proving all selector values occur. Some frame identities, audio parameters, formation stream boundaries, tile assignments and trailer fields remain tentative.
