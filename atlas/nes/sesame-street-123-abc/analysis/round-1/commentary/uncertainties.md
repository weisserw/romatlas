# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 review

Question locations below refer to [the local source](source/game.asm). File intervals include the iNES header and both endpoints. [Structural policy](../evidence-policy.md) applies. Compare against the [pass notes](../analysis/pass1/evidence.md) and the physical views in review.json before changing a boundary.

* **04007–04009, 08007–08009, 0C007–0C009, 10007–10009, 14007–14009, 18007–18009, 1C007–1C009** follow seven reset copies. See lines 8942–8954 and 31235 onward. The X argument survives entry at the serial reset and is used by TitleBoot. Compare the embedded jump destination with the shared warm entry selected by both menu engines. Distinguish the structural destination in a repeated reset template from the next physical fetch after MMC1 forces [14,15] high. No execution of the seven candidate suffixes is claimed.
* **07C2A–07C2D**, view [0,1,2,3], line 15756. NumSpawnAnywhere checks the same per-pass allocation count as the two object-relative emitters. The unconditional transfer bypasses the possible flag read and a branch with identical successors. A bounded comparison of direct targets and initialization of the apparent operand could distinguish timing padding from an orphan entry.
* **0B210** and **0E0BD**, view [4,5,6,7], lines 20834 and 25695. A tail jump to the split frame precedes one isolated RTS candidate. The other is adjacent to a three-color stream. Compare single-return entries in AbcCustomizeVariant and the use of callback slots, without assuming that the two bytes share a purpose.
* **0C6CC–0C6D0**, same view, line 24251. AbcFindExit calls AbcProbeNeighbor up to three times and checks carry. A pair of pulls could skip that check and return a negative result to the outer caller. Compare the stack depth and expected result to the established NumHoldLanding exit (line 9080, different layout, four pulls), then test whether the neighbor probe or any alternate entry actually supports this escape. Normal success and failure exits precede the gap.
* **0E00E**, same view, line 25576. AbcTestOccupied exhausts both outcomes before a lone FF and the sequential block tag. Compare the exact preceding padding and boundary positions in the eight lower halves of the 16 KiB blocks.

### Limits on interpretation

The launcher, both activity pairs and the conditional upper reset views reuse CPU addresses. Indexed aliases describe the operand base, including addresses biased by a selector. The symbol at a shared scratch byte describes the local use or its principal use in a wider group. Cross-frame timing and object identity often remain less certain than memory traffic. The code establishes the score, display and command mechanics, but exact character identities, every individual note sequence, all mixed-data sub-boundaries and tile use on unvisited screens are unresolved. Named pictures, curves, masks, layouts and command tables use the observed indexed operands, split pointers, field strides and consumers. No coverage or reachability claim follows from a name.

The short instructions assembled in RAM are explained at their writers. Shape page five is a 4 KiB pattern selection, not a physical PRG slot. The board and word scenarios include artificial setup. No further gameplay or new structural annotation was used for this commentary pass.
