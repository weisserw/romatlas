# Commentary uncertainties

## Pass 002

The [listing](source/game.asm) marks four $60 bytes as Manual Data under the user-authorized fallback. Lines 1219, 6947, 18840 and 30444 correspond to physical $0064E, $03579, $091C8 and $10261. Each could be a separate RTS or a separator. The [prior checks](../analysis/redirect/r01-tails/review.md) of aliases, synthetic returns and selectors found no independent entry or specific data role. No new reachability evidence.

The primary engine roles of scratch bytes are reflected in [symbols](source/symbols.inc). Several bytes have different meanings in menus, boss scenes, audio and temporary pointer arithmetic. Actor field names reflect the common movement record. The scripted actors also overlay that memory with packed parameters. Spatial interpretations of the two board pages and individual tile interactions are inferred from the reads, writes and shifts. Enemy names, the intended use of individual scene bits, exact boundaries inside mixed animation assets and the complete music score grammar remain uncertain. Index origins can precede the first byte read. OverlayEntry and UpperEntry denote CPU window contracts. They do not guarantee a resident physical bank.

Stage and completion index names follow [the replay notes](../analysis/p1/README.md). The artificial late-game paths establish local behavior only. No new natural reachability claims.
