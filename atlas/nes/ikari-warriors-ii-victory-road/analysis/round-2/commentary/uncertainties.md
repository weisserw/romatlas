# Pass 002 interpretation notes

PlaySample at game.asm line 22940 uses the doubled local selector for both pointer lookup and the initial stream displacement. The 69 pairs omit page one's indices 1 through 4 and repeat one pair apiece on pages 2 through 5. The first five pages each share a stream among twelve pointers. Page 6 has nine distinct streams. A negative lookahead ends playback. Natural sound choices remain uncertain. See the [previous review](../analysis/round-1/commentary/uncertainties.md) for event masks, actor naming, allocator carry and other unchanged limitations.

[Shop evidence](../analysis/gameplay.md) comes from artificial entry through opponent selection. Debiting admission was observed. The purchase cap and prices follow the code and paired records. No assertion about winning or receiving a reward. Static score and shot exits have compatible register and stack contracts but no confirmed incoming routes. The scroll fragment resembles shifted calls. Its build history is unknown.

## Remaining redirect questions

Physical file offsets include the header. See [prior controls](../analysis/redirect/r1/review.md) and the individual Unknown comments in game.asm. Test a shared convention for spare returns versus distinct exits at $030AC (score restore), $31F45 and $32D96 (actor tails), $3C71B (title reset), $3CA03 (blank row), $3CFF4 (palette tail) and $3E418 (message loop). Each is one byte. Keep data boundaries independent of the exit hypothesis. In particular the six palette checks establish no extra reads from the tail.

At $3CF23+3 compare other task handoffs for an independent transition to the interlude with a compatible stack. The known timeout route establishes the destination only. The preceding transfer returns elsewhere. These eight intervals remain unresolved.
