# Pass 002 interpretation limits

[Previous questions](../analysis/round-1/commentary/uncertainties.md) and [R1 findings](../analysis/redirect/r1/result.md) explain the static contracts. All earlier gaps are classified. No new structural contradiction arose during commentary.

* [Password records](source/game.asm#L9172) have twelve rows of four bytes. The first byte’s role is unclear. The final row agrees with the loss capture. Password entry was not replayed.
* [Audio vectors](source/game.asm#L11482) compose thirty handlers. The six-bit mask alone permits additional selectors. The actual command vocabulary and individual voice field interpretations remain tentative.
* [Plan choices](source/game.asm#L15127), [ball attachment](source/game.asm#L18563) and effect names describe inferred roles from state changes and coordinate calculations. The dispatch tables establish potential paths. Natural selection of every entry, player intent and precise meanings of cues and poses remain uncertain.
* [Transfer skip](source/game.asm#L23442) preserves the observed interior TAY without attributing execution to the enclosing NOP. [Mismatch path](source/game.asm#L30522) rejoins interrupt code with a saved status byte. Successful recovery is unproven. CPU $BE79 still depends on the active pair.
* The [descending row offsets](source/game.asm#L23390) fit two nametable ranges spaced $0800 apart. These offsets and the [two-byte fragment](source/game.asm#L24623) have no established precise consumer. The latter matches a RAM address, which alone does not establish a pointer. Internal divisions of large graphics and command resources remain approximate.
