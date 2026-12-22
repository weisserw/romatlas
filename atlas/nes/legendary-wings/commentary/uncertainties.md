# Commentary uncertainties

## Pass 003

File $182CF (PRG 12, CPU $82BF with slots [12,13,14,15]) is Manual Data by user exception. Its meaning remains unknown. The [choice loop](source/game.asm#L5585) skips this $60. WaitFrame returns to the backward jump. Start branches directly to ConfirmChoice, which returns the decision in carry. The [stage selector](source/game.asm#L6019) branches to [its RTS](source/game.asm#L6047), so a leftover return is plausible here. The [previous review](../analysis/redirect/r2-choice/review.md) found no independent entry, synthetic return or literal consumer that settles the question. The classification implies no execution.

[Scene exit](source/game.asm#L1965) uses accent index six for type two. The [artificial test](../analysis/exit2.log) supports the three byte read across the code boundary. Intentional palette selection remains uncertain. [Dispatch analysis](../analysis/redirect/r1-dispatch/notes.md) supports the mechanical roles of handlers without proving all selector values occur. Some frame identities, audio parameters, formation stream boundaries, tile assignments and trailer fields remain tentative.
