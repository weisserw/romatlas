# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for current source

Reviewed all 657 physical entries from pass-001. The 974 [review units](review.json) partition the 262,125 classified bytes across the header, all PRG and CHR windows, including 20,499 bytes of code. Ten unknown intervals totaling 35 bytes have boundary notes and retain their original classification. Nothing in the classified source remains deferred. Final editorial acceptance is pending.

The [assembly](source/game.asm) now names 1,209 code entries and branches, with 510 explanations at routines or important steps. RAM aliases distinguish the landing, credits, game and transfer workspaces. See DispatchAudioCommand for voice stream decoding, DrawInlineRectangle for the stacked return adjustment, LoadSlotState for sparse field masks and ReadSpawnTriple for the event cursor. Fixed-bank calls distinguish landing and sprite generation at the same lower CPU address. Stage resource blocks include labeled directories and format notes. Some actor identities and record tails remain uncertain. See [structural questions](uncertainties.md).

The configured toolkit [verified](verification.json) byte identity after rendering and again after the final naming pass. ROM SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd. Source SHA-256 4760f755459a9802975fafbf86e4e0c93656151752b7c1308e9ab538248953a3. The [reading copy](reading-after.asm) was refreshed afterward. Map and internal state match both frozen inputs at 9e8ea805cb5bdfb68cb044fa91de93039dd34fa7a828e615c7d8147a746dd982. Review reflects this exact baseline. The round-specific scripts in analysis/r1 are historical aids and would overwrite edits if rerun.
