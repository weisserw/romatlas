# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2 · pass-002

Two physical bytes remain ambiguous. See [evidence](../analysis/redirect/r1-contracts/review.md) and [residual ledger](../analysis/d2/gaps.txt). Redirect should distinguish standalone returns from literal values only if a revised entry or storage model supplies evidence beyond opcode shape.

- $1124, game.asm line 3217, CPU $9114 [0,1,14,15]. Both string exits already return. A matching word in DMC material does not establish an independent entry.
- $180CC, line 19288, CPU $80BC [12,13,14,15]. RestorePresetInputs jumps away. EffectVectors begins one byte later, so its indexed words do not cover this byte.

[Round 1 notes](../analysis/round-1/commentary/uncertainties.md) retain the old six-gap review and broader semantic limitations. The two object descriptors now have supported five-byte bounds. MenuFrames needs page 0 even though MenuObjects resides in the fixed window. The descriptor does not establish equivalent frames on every page. CompareSeven has a static return contract but no identified caller or timing purpose. Natural selection of effect 12 remains unclear. ReturnWithVolume and MaxLevel have shared storage, documented in the source and [toolkit report](../analysis/toolkit-issues.md). The 48 observed loads at MaxLevel do not establish execution of the enclosing BIT.

The [final redirect review](../analysis/redirect/r2-boundaries/review.md) also found that ResultsMain fills the callback slot and that the two comparable audio restore jumps have different successors. Neither suggests a repeated return convention. Both bytes retain their original physical boundaries.
