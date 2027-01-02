# Round 2 uncertainties

[Round 1 questions](../analysis/round-1/commentary/uncertainties.md) and the original [reading copy](../analysis/round-1/commentary/reading-after.asm) remain available. [Pass 002](../analysis/pass2/handoff.md) accepted six static entries. Natural execution of each remains unresolved. ReturnZeroResult has the weakest context. Nothing establishes a link with the slope probe's caller.

C1-Step is partly resolved. See [grid checks](../analysis/redirect/r01-contracts/checked-cells.txt) and [prior interpretation](../analysis/redirect/r01-contracts/handoff.md). Rechecked room zero under 0/1/14/15. X page 3 pixel $A0, Y page 0 pixel $90 reads $42 at physical 0x1B1D via $9821, $9825 and $9A73. The upright class-four loop cannot end by its comparison alone. Normal approach to that cell before correction remains unknown. This affects behavior only.

## Questions for redirect

Four one-byte intervals remain structurally ambiguous. [Pass 002](../analysis/pass2/handoff.md) and the [earlier rejection review](../analysis/redirect/r01-contracts/handoff.md) explain the alternatives. Lines below refer to the current [reading copy](reading-after.asm).

* R1-Drop [14C8A,14C8B) 10/11/14/15 line 21690. Can another three-way inline dispatch with the same stack contract demonstrate a separate return immediately after its last word? None of the three pointers here selects it.
* R1-AudioReturn [18080,18081) 12/13/14/15 line 28719, R1-VelocityReturn [1ED56,1ED57) and R1-ResetReturn [1FDE2,1FDE3) */*/14/15 lines 36087 and 38727. Compare both neighbors of independently entered return pairs against one-byte data and alignment examples. Distinguish the audio command target, arithmetic boundary and reset boundary individually. Repetition by itself leaves literal data possible.
