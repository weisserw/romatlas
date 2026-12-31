# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* File [$8002,$8003), fixed CPU $FFF2, remains Unknown. [The preceding hook](source/game.asm#L14171) already returns after an empty extension. The vectors choose the ordinary NMI and reset entries. Redirect can test independent interrupt or jump-table contracts and whether the adjacent mixed trailer supplies any positive constraint on its first byte. No use of this byte is assumed.
* The sample tail at CPU $9BEA lies beyond the exclusive final clip pointer. The trailing sprite parameter bytes after 112 ordinary flip pairs have no confirmed consumer. Matching texture or proximity alone does not establish either use. The extra reads at HoldFrames + 121 really do supply tile numbers on the special display path, but the intended visual effect is unclear.
* The startup CHR mask check can restart the game. Its purpose is uncertain. The port-one bit-two escape counter is described as a port signal because this controller configuration has no proven natural source for those changes.
* Move names describe coordinate and timing behavior. The mapping to exact wrestling terminology and intended meanings of some sound cues remain tentative. In particular, identical-column steering can retain Y, and one reserve step compares against literal 27 instead of the cached column. These are direct assembly observations with no repair implied.
* The earlier question about CPU $F2E6 is resolved mechanically. Tasks at $F28C and $F299 pass the two four-byte records to $F1C3. Each record contains a RAM digit pointer and PPU destination. No structural change required.

## Redirect disposition • R01-FFF2

The [redirect review](../analysis/redirect/r01-vectors/review.md) tested the interrupt and trailer question above. No transfer to the byte emerged. The standard header candidate fails the size and checksum tests. Neither observation establishes the start of the adjacent generic trailer. Keep the byte Unknown pending independent evidence. Sprite mask indexing is bounded to 256 bytes by the eight-bit doubled index, leaving 55 trailing bytes beyond that lookup.

The [unpatched round 35 route](../analysis/redirect/r01-vectors/outside.log) confirms the title shortcut starts outside the ring. The [tag route](../analysis/redirect/r01-vectors/transfer.log) used edited coordinates to reach the corner condition. It confirms B starts the exchange and the active slot changes. These observations do not establish natural traversal of every selectable round or every corner.
