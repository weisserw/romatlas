# Pass-001 editorial acceptance

The reviewed assembly covers the complete current inventory. Four bytes retain their unresolved structural status. The [redirect review](../analysis/redirect/r001-contracts/review.md) and coordinator decision resolve the outstanding investigation requests in [uncertainties](uncertainties.md) for this checkpoint.

## Findings and corrections

* The [five DMC pairs](source/game.asm#L20736) resolve to $C540–$CE01, $CE40–$D79F, $D7C0–$E3E5, $E400–$E9CB and $EA00–$EDCB. The third crosses $E000. Corrected the previous last-stream claim in the [source](source/game.asm#L20746), region summary and unit summary. The end pointer supplies the DAC seed and the span is shifted right four for the length register. The pairs describe software bounds, without asserting a hardware fetch of every byte in each interval.
* [Engine playback](source/game.asm#L20640) now names the independent $C140 and $C521 pointers, the loop bit shared by both rate writes and the existing DMC activity mask at the one-shot wait. All source line numbers, labels, instruction addresses and physical extents were preserved.
* Checked the [split PC assignment](source/game.asm#L11006) against [the scheduler](source/game.asm#L22976) and the [defeat sequence](source/game.asm#L9872). The three map hooks start beyond their separate one-byte gaps. The engine restarts before the fourth gap. Existing comments explain the competing interpretations. No new assignment or unsupported reachability claim was added.
* Checked the inventory partition, every code unit's named source target and physical bank, the four unknown offsets and full code segment coverage. Searched all direct transfers for raw address operands and the source for generated region labels. No residual matches. The baseline and state snapshots match the current map and state. Prior reviews outside the affected ranges remain valid.

The final source still records the limits of asset subdivision, scratch aliases and the purpose of the repeated mapper write. The [verification report](verification.json) and [reading copy](reading-after.asm) accompany the [review records](review.json).
