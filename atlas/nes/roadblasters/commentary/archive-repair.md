# RoadBlasters archive repair

The archive recipe could not reference newly quoted assembly strings in the frozen baseline. It stopped at the first space-filled tip. The assembly itself already produced the correct bytes.

I checked all 39 affected rows against the original cartridge image and reviewed the resulting changes in game.asm. Physical offsets include the header and exclude the end of each range.

| Table | File range | Change |
| --- | --- | --- |
| RallyTips | 120132–120516 | Reference each 24-byte row in image.nes and describe its role. |
| StatusMessages | 127110–127230 | Reference each 12-byte HUD row, including the duplicate shield entry. |
| RallyNames | 130084–130276 | Spell each 14-byte name in hex and retain its starting rally and flag operands. |
| BuildCredit | 131002–131082 | Reference the complete credit including padding and carriage return. |

The local backup in analysis/archive-repair-backups/ preserves the original assembly, options and verification records. The revised options add this report and retain the game profile and all previous document choices. The [US cartridge record](https://nescartdb.com/profile/view/419/roadblasters) confirms the 1990 release and the [NES manual](https://www.world-of-nintendo.com/manuals/nes/road_blasters.shtml) describes the 50 rallies and fuel pickups.

The strict commentary audit passed for 500 regions and 722 unit records. The rebuilt 262,160-byte image matched the input byte for byte. The workspace checks confirmed the refreshed reading copy, source hashes and unit labels. No line numbers, labels, classifications, review credit or frozen inputs changed.

The disposable archive probe restored the exact annotated source, rebuilt a byte-identical image and reported editorial completion. Only the temporary destination was tested.

The new row comments summarize text. Exact wording and spacing remain available from the original image and local backup. The [interpretation limits](uncertainties.md) still apply.
