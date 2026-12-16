# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 review and redirect questions

Physical ranges below are half-open, including the header. The four entries are research suggestions without previous lead IDs. All four remain Unknown in the baseline.

- **$19460–$194C2, bank 12.** [DispatchSecondaryActor](source/game.asm#L11597) forms a word index at $B450 and a second word index from slot state. Track the types installed by bank 5 and test whether the first-level pointers and their inner lists share a consistent endpoint. Check the earlier slots independently if one index fails.
- **$27BD5–$28010, bank 19.** [CheckWorldDelay](source/game.asm#L17793) ends before the fixed bank's separate $DBCD transfer at file $27BDD. Start with the $FA65 pair contract, inspect the new handler and its continuation at $DBCE, and leave the prefix independent.
- **$22E3A–$22EA6, bank 17.** [ChooseArea](source/game.asm#L25535) selects pages 16 and 17 before jumping to $CE30 at file $22E40. Follow its direct edges up to the accepted initialization entry at $CE96. Distinguish any intervening constants and the six-byte prefix.
- **$13C86–$14010, bank 9.** [RunDemo](source/game.asm#L25372) selects pair 8 and 9 before calling $DC76. Trace the stream reader and inspect its index/termination handling before bounding the adjacent demo records.

Object and scratch names reflect the most visible uses. In particular the object, menu, sound and cutscene work areas are reused. Card ranking recognizes suits, sequences and grouped ranks, but the names of every payout category remain uncertain. Sprite, screen and sound regions include packed or mixed records whose precise internal boundaries remain open. Named window equates alone do not certify a code entry, effective page or natural route.
