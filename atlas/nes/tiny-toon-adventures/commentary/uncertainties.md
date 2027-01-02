# Commentary uncertainties

The [redirect review](../analysis/redirect/r1-b837/review.md) checked biased and split transfer mechanisms, stack use, record widths and alignment. Pass-002 assigns generic Data by user authorization to physical [$0B847,$0B848) in PRG 5. Its meaning remains unresolved. CPU $B837 refers to this byte under [4,5,14,15]. Three variants and two sides account for all twelve coordinate bytes before it. No supported entry reaches CPU $B837, and its value alone cannot distinguish an abandoned RTS from data. Reopen only with independent evidence for an entry or record boundary. The control flow of unobserved handlers is conditional on entry.


DrawBestScoreBanked (game.asm line 40868) reaches the best-score source with A left at $31 by the pair switch. Its destination and ordinary caller remain unclear. CreditRow and CreditColor name the uses of ObjSpeedX+14 and ObjSubX+14 during the credits. Scratch and slot names apply to the named path and may represent other fields in different modes. Actor descriptions based on state transitions are functional interpretations. They do not establish the identity of every sprite or natural reachability of every entry.
