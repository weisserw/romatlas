# Editorial acceptance · pass-002

Reviewed the current [assembly](source/game.asm) and [inventory](review.json), reusing the prior review for unchanged source. The [targeted checks](../analysis/r2/editorial.py) covered the physical partition, unit containment, code start and end comments, named definitions for every classified unit and all 228 distinct direct subroutine destinations. No direct memory, jump or branch operand remains a bare hex address. The four unknown unit names are inventory identifiers only. The source describes their boundaries beside binary spans.

## Corrections

- Both engine copies now use SoundHandlers for the low-nibble dispatch and PeriodScaled for the end of the eight three-byte shift steps. This distinguishes the computed target from a normal single-entry call. Physical copies retain their own symbols.
- The editor uses the same named direction bits as the controller reader. Left restores the inactive mask at one and wraps the cursor at zero. Down isolates a bit. There is no established connection between each bit and a particular channel.
- Checked the DMC starts and lengths against the stored pairs and the local NES adapter’s register interpretation. The nominal byte count is sixteen times the length register plus one. The first request ends at CPU $ECF0. The second would reach $F130, which includes executable bytes from $F000 on. Data classification still stops at the first code boundary. These are possible reads if the requests complete, with no claim of observed playback.

## Limits

No editorial backlog remains. The [four gaps](uncertainties.md) retain six unknown bytes. Their adjacent returns and alternate-bank continuations were checked during [redirect](../analysis/redirect/r2-delta/review.md). Debug selection, historical purpose, complete stream boundaries and finer animation meanings remain open. No maps, ROM bytes or execution evidence changed. Editorial acceptance is independent of structural completion.

See [audit result](audit.json), [verification](verification.json) and [reading copy](reading-after.asm).
