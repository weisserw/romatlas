# Pass-003 questions for redirect

[C6–C8](../analysis/round-2/commentary/uncertainties.md) led to [R2-01](../analysis/redirect/r2/handoff.md). [Checks and exclusions](../analysis/r3/handoff.md) include both edge crossings and selector targets. The isolated bytes now marked data may once have been instruction fragments. Their original use remains uncertain.

C9 covers the [four remaining intervals](../analysis/r3/unknown.txt). Can local layout distinguish a spare byte from an independent instruction where both fit? A useful new observation would be a shared placement rule across independently anchored records or a separate control path that consumes the candidate in context.

* At [03FFA](source/game.asm#L1640), compare the distance from the last complete mask to the reset copy against other independently delimited bank tails. An isolated Y initialization has no demonstrated connection to that copy.
* At [0ADA1](source/game.asm#L2575), test whether independently bounded list groups have a consistent extra trailer. The carry path enters the routine after this byte.
* At [1C1AE](source/game.asm#L13711) and [1F71C](source/game.asm#L22780), a separate entry would need a matching stack contract. The event dispatch and IRQ vector already resolve elsewhere. Repeating the same word scans cannot establish either role.

The apparent alternate startup uses register pairs resembling MMC3 on an MMC1 cartridge. The origin, cross-bank calls and availability of the ten-button route remain uncertain. Several cue meanings and subdivisions within mixed sprite and audio data are still unclear.
