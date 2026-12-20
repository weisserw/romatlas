# Round 2 uncertainties

[Prior questions](../analysis/round-1/commentary/uncertainties.md) and [redirect evidence](../analysis/redirect/r1/review.md) support the changes. Trap classification establishes no ordinary continuation or observed use. Playback of the two trap selectors, use of the duplicate high PRG debug check, display of EndSceneGroup and local use of the partial motion image remain uncertain. Scratch aliases reflect local use. Track ends, individual script boundaries, descriptor layouts and specific artwork identities remain partly unresolved.

The two low PRG bytes in [game.asm](source/game.asm) at file $50C3 (line 9480) and $6B4D (line 13068) remain unknown in banks [0,1,2,3]. Neither the shared return nor the unconditional jump immediately before them establishes entry. For redirect, distinguish standalone empty handlers from isolated bytes only if an independently bounded dispatch or stacked return can select them. The literal crossing instructions at $3110 does not establish such a dispatch. No new structural leads.

[Final redirect review](../analysis/redirect/r2/review.md) checked the independent handler and stack alternatives. Both intervals remain unresolved.
