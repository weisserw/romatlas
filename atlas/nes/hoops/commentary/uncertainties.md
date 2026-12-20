# Commentary uncertainties

[Physical $1982F–$19830](source/game.asm#L5493) at CPU $981F–$9820 with MMC1 slots [12,13,14,15] matches the two background palette IDs immediately following [LoadCourt](source/game.asm#L4255), called by RestoreShotView. The [shot choices](source/game.asm#L5251) preserve the court order. [Pointer and dispatch checks](../analysis/redirect/r2-scroll/review.md) found neither a reader of the second pair nor an entry supporting BRK. A break could resume at the scroll walker. Keep both bytes as generic data unless new evidence establishes a use.

Selection of spare exits and break handlers remains unproven. Player attributes and AI names reflect their consumers. Some flag meanings, scene variations and rule choices remain tentative. Sparse tails, mixed graphics and sound pools lack proven last-used records. Individual CHR tile use remains open.
