# Round 2 questions and corrections

## Displaced audio targets

Correct the evidence text of region-598, file $0B7F1–$0B80E inclusive, at the next structural revision. [Pass-002 review](../analysis/r2/review.md) and [annotation input](../analysis/r2/apply.py) describe CPU $B7D3 as an operand. In slots [4,5,14,15] both targets of [ReadDisplacedSound](source/game.asm#L12610) are aligned INY opcodes. $B7D3 maps to file $0B7E3, the existing command-one path, and $B799 to $0B7A9, the duration read. Check with python3 analysis/r1/read.py b7e3,c b7a9,6 b803,c. Both operands still differ by $20 from the earlier calls to the pointer advance and stream restart. The copy boundary stands. The new destinations do different work, and actual entry remains unknown. Map and state are unchanged by commentary.

## Remaining structural questions

[Pass-002 residuals](../analysis/r2/review.md) identify the torn three-byte seams at files $19661, $1E968 and $1E9F8. Compare a common relative shift against independent neighboring instructions and operands before inferring any additional fragment. The NOP runs and isolated returns lack a discriminating entry or alignment rule. The INY at $55ED could adjust a cursor, but the known path goes directly to the add. The EOR immediate split across $1000F and $1C010 remains subject to [NES-001](../analysis/toolkit-issues.md).

The prior actor, audio and display questions led to structural additions. Several apparent scene calls still point into operands or tables. PrepareLegacyDisplay assumes no specific incoming ServiceIndex. With zero, its pair-six call selects a null word. The local palette and scrolling loops establish mechanics only. The [earlier notes](../analysis/round-2/commentary/uncertainties.md) record the initial questions and limitations on shared storage and game meanings.
