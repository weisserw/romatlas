# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

[Source](source/game.asm) lines 1219, 6947, 18840 and 30444 preserve the four one-byte holes at file offsets $0064E, $03579, $091C8 and $10261. They contain $60 after a return or unconditional transfer. Check for synthetic returns and separate selector entries before assigning a role. In particular compare the neighbouring slot tails and the minus-one destinations used by DispatchEight and CallBank. The vector lookups used here do not independently establish entry to these bytes.

The primary engine roles of scratch bytes are reflected in [symbols](source/symbols.inc). Several bytes have different meanings in menus, boss scenes, audio and temporary pointer arithmetic. Actor field names reflect the common movement record. The scripted actors also overlay that memory with packed parameters. Spatial interpretations of the two board pages and individual tile interactions are inferred from the reads, writes and shifts. Enemy names, the intended use of individual scene bits, exact boundaries inside mixed animation assets and the complete music score grammar remain uncertain. Index origins can precede the first byte read. OverlayEntry and UpperEntry denote CPU window contracts. They do not guarantee a resident physical bank.

Stage and completion index names follow [the replay notes](../analysis/p1/README.md). The artificial late-game paths establish local behavior only. No new natural reachability claims.

## Final review

[Redirect](../analysis/redirect/r01-tails/review.md) checked the bank aliases, synthetic returns and related selectors suggested above. None supported an independent entry or a specific data role. The updated local notes preserve those outcomes. VideoLimitPlusOne is the interrupt conversion limit plus one. This corrects the earlier life-count interpretation. See [editorial review](editorial-audit.md).
