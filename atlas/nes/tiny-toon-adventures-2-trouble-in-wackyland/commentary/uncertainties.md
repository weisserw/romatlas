# Round 3 uncertainties

[Pass 003](../analysis/pass3/handoff.md) assigns four isolated $60 bytes to Manual Data by user exception. No new structural evidence, reachability or consumer follows. The [prior comparison](../analysis/redirect/r02-singletons/handoff.md) leaves an independent return and a non-code byte possible in each case. The files use physical offsets including the header. Banks below are effective 8 KiB PRG slots in CPU order. Asterisks leave switchable slots unspecified.

| File offset (hex) | Banks | [Reading](reading-after.asm) line | Remaining ambiguity |
|---|---|---|---|
| 14C8A | 10/11/14/15 | 21690 | None of three dispatch words selects this byte. A fourth would overlap the handler. |
| 18080 | 12/13/14/15 | 28719 | Both command slots select the preceding return. |
| 1ED56 | */*/14/15 | 36087 | The parallel subtraction only supports the preceding return. |
| 1FDE2 | */*/14/15 | 38727 | The mapper helper returns before this byte and reset starts after it. |

[Round 2 limitations](../analysis/round-2/commentary/uncertainties.md) and [earlier questions](../analysis/round-1/commentary/uncertainties.md) still apply to unchanged source. Natural entry into the six static paths remains uncertain. For C1-Step the page subtraction prevents equality in the upright class-four loop. Ordinary approach to the checked cell before correction remains unresolved. No new investigation this round.
