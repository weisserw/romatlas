# Pass-002 editorial review

Compared both frozen artifacts with their successors. The only new region is 917. Both generated baselines have identical assembly after removing its new comment block. Layout, physical image and all previous CPU views agree. Checked the previous assembly against its audit hash. Matched all 917 review boundaries, retained review credit on 916 identical records and reviewed the new Data entry independently. Source lines remain stable.

[Source](source/game.asm) lines 24122–24139, 24650–24678 and 25721–25778 trace the stage lookup and the four quadrant groups up to the exception. The fourth shift supplies carry to the address sum. The [prior checks](../analysis/redirect/r1/review.md) found no qualifying tile in scene nine or supported branch or return target. The effect begins one byte later. The manual exception adds no execution evidence.

Checked long stretches between comments in the expanded listing. Score and balance stores and terrain clears repeat a single operation. Added local explanations for slot exhaustion, heading selection, low-byte vertical wrap, zero-result fallthrough and scroll clamps. Distinguished the two muzzle heights and named the stage palette loops and shared defeat cleanup. The retreat at line 16140 changes horizontal mirroring near the top. Both flag values retain priority. Checked the inventory against this correction and preserved source locations.

At lines 23906–23955, the bottom quadrants write into cleared columns. Both column indices select $F0, retaining the high nibble during top insertion. Checked all 36 bytes at line 24029. The first eight are descending one-bit masks with no direct operand in the generated assembly. Their use remains unknown.

No deferred ranges or known editorial gaps. See [uncertainties](uncertainties.md) and [audit result](audit.json).
