# Pass-005 unresolved meanings

The user authorized Manual Data at confidence zero for these five bytes alone. [Prior evidence](../analysis/redirect/r4/handoff.md) still leaves code and data equally possible in the sense that neither is excluded.

* [03FFA–03FFB](source/game.asm#L1640) could initialize Y or hold spare literals before the independent reset fragment.
* [0ADA1](source/game.asm#L2576) follows the last area list terminator. The carry path skips this possible RTS.
* [1C1AE](source/game.asm#L13920) lies between the test exit and the selected no-op. A separate RTS or spacer fits.
* [1F71C](source/game.asm#L23249) could be RTI or spare data. EnableNmi returns before it and the IRQ vector goes elsewhere.

Only independent evidence of an entry or packing rule would warrant reopening these interpretations. Prior [fragment and cue limitations](../analysis/round-4/commentary/uncertainties.md) still apply. No new redirect question.
