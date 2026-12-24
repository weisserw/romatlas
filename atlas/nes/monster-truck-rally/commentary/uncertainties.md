# Commentary uncertainties for pass-002

The [R1-RTS review](../analysis/redirect/r1-contract/review.md) supersedes the initial [questions](../analysis/round-1/pre-editorial/uncertainties.md). Both isolated bytes in fixed PRG bank 3 are now Manual Data under the user exception. Their meanings remain unknown.

- [Physical $7848, CPU $F838](source/game.asm#L10642). Draw Bridge piece $30 tail-jumps into the shared ramp range test. In-range and cleared-height exits both return elsewhere. The artificial Draw Bridge sample reached the shared calculation. Neither that path nor the dispatcher establishes a role for the intervening $60.
- [Physical $7F74, CPU $FF64](source/game.asm#L10943). Sprite clearing returns at the prior byte. The two matching word patterns are [packed track codes](source/game.asm#L5455) consumed as bytes. No supported alternate entry or data extension distinguishes a redundant return from a spare byte.

Sled Pull distance, Donuts sector order, the penalty counter and cars-smashing tally have direct consumers and screen labels. The physical unit of sled distance, the intended visual meaning of strain and the natural reachability of all shortcut states remain uncertain. Course windows overlap. Individual sound stream boundaries, the original organization of shared arrays and the identities of every CHR tile remain open. These limits leave the code and data mechanics documented.
