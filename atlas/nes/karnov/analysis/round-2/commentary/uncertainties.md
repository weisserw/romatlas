# Pass-002 uncertainties

Three physical bytes remain unknown. For redirect, [D2](../analysis/d2/handoff.md) and the [source](source/game.asm) distinguish entry from coincidence.

* Bank 11 at 17974 and 17B9D (lines 10586 and 10930). RTS increments the biased event words B964 and BB8D, skipping both bytes. The arena table stops before the first. Is there a separate dispatch using unadjusted targets, or a repeated layout independently delimiting these returns?
* Bank 14 at 1C4F2 (line 17864). LocateNametableCell has already returned, and LocateAttribute starts at C4E3. Is there a distinct empty handler contract or a comparable remnant with independently established bounds? Merely stepping into any of these three bytes as RTS cannot distinguish the alternatives.

Bank 13 at 1A4BD and bank 15 at 1FCA1 and 1FE7B are now data. The zero's purpose, the original order of the repeated blocks and the entry into the alternate shot sequence remain uncertain. The [earlier audio and game interpretation limits](../analysis/round-1/commentary/uncertainties.md) still apply, including the command words inside SoundHeaders, enemy identities, stage tails and shared RAM.
