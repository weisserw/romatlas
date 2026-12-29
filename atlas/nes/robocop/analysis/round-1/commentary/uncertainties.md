# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

All offsets below include the header. The [D1 handoff](../analysis/d1/handoff.md) records the original bounds. These are redirect questions, with no change to the frozen map.

* At [file $1C34B–$1C34D](source/game.asm#L18537), a hypothetical JSR WaitFrame would present zero to SelectResourceWindow. Compare the stack and return contracts to other alternate entries and look for a corresponding wait plus bank swap. A real caller would help, but the test is whether the combined constraints distinguish a wrapper from incidental bytes.
* At [$14129](source/game.asm#L6999) the tenth word ends before the lone $60. Compare against other actor directory ends, particularly the in-table default returns and the independent palette boundaries in bank ten. At [$14DC2](source/game.asm#L8566), the preceding jump shares a tail with the opposite travel routine. Check how this bank handles exits around shared tails. The other returns separate [range sprites and timer](source/game.asm#L2765) at $D51E, [HUD and pickup routines](source/game.asm#L12451) at $16BA6, [address helpers](source/game.asm#L18921) at $1C574 and [NMI directory and jobs](source/game.asm#L21565) at $1DADD. Compare their distinct layout constraints separately.
* At [$1A4C3](source/game.asm#L17162), inspect the effect parser's possible alternate returns and alignment before treating zero as a stream byte or spacer. At [$20009](source/game.asm#L26294), test the isolated $84 against physical trailer patterns and possible register or data references independently of the known fill and vectors.

Actor names describe visible state changes, movement and interaction. Exact identities, some scratch aliases and natural routes to alternate entries remain uncertain. The data notes reuse D1's boundary and consumer checks, supplemented by operand and control-flow review. Labels inside resources give access points, without asserting a unique semantic role for every byte to the next label. The short scene parameters in bank twelve still lack a clear consumer. Audio effect commands and the apparent absolute shift into the MMC3 IRQ register area are described mechanically. No new execution coverage is claimed.
