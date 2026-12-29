# Commentary uncertainties

## Round 2 · pass-002

[Round 1 questions](../analysis/round-1/commentary/uncertainties.md) have [reviewed outcomes](../analysis/pass-002-review.md). The [title test](source/game.asm#L16130) is a static interpretation with no known entry. Both paths lead to placement. The observed [callback](source/game.asm#L11530) and the [page-five records](source/game.asm#L16516) now have distinct boundaries.

[Progressive selection](source/game.asm#L12817) compares selector numbers. The [round 2 static check](../analysis/redirect/r2-selector/report.md) resolves the earlier question about 36 versus 37. With [attribute zeros](source/game.asm#L10726) in the sum, selectors 36 through 63 all reach the same eight-part list at file $D9CA. These reads add no new list boundaries. [LocateComposite](source/game.asm#L11630) sums through index zero only for selectors $01–$80.

Trial index 55 first permits selector 64 arithmetically. The [copy](source/game.asm#L11663) would then start inside grid 7. With unit PPU increments it would write 1,039 bytes through grid 112, wrapping within $0300–03FF four times. No ordinary route this far, timing or resulting display has been established.

The caller of [PositionGenerators](source/game.asm#L4976), the reason for the overwritten load in [InitCountRound](source/game.asm#L5582), the purpose of the [vector prefix](source/game.asm#L16414) and the [final page-five byte](source/game.asm#L16534) remain unresolved. The [lane bounds](../analysis/redirect/r2-selector/check.txt) agree with all three rows of LaneCenters, but active selection reads the rows directly. The [earlier checks](../analysis/redirect/r1-title/report.md) support retaining their existing structural roles. Exact pattern reuse and natural selection of every list are unconfirmed. No open structural conflict identified.
