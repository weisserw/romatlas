# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The static saved-X return at [RestoreSavedX](source/game.asm#L10564) matches the stack layout near the transition paths, but a direct caller is unproven. [DirectionTail](source/game.asm#L1835) contains a self-address without a credible control edge. The separate default path replaces both result and flags. The two skipped NOP bytes at [SoundSeparator](source/game.asm#L2052) are consistent with fill. The short movement transforms, immediate removal, side probe, contact clear, OAM tail and audio wrapper agree with their adjacent field and return contracts. No boundary change indicated.

The large mixed banks combine map rows, attributes, object templates, text, stream commands and graphics. Indexed loads, repeated rows, masks, pointer consumers and prior gap inspection support the described structures. The exact use of all tails, the programmer text, individual pattern subjects and each actor's in-game identity remains open. Names describe observed operations or the most likely static role. Shared RAM can have additional roles, particularly on menu and script paths. A direct sound request temporarily changes the mapped pair without changing the foreground selector. Follow intervening mapper calls before interpreting any low-window operand.
