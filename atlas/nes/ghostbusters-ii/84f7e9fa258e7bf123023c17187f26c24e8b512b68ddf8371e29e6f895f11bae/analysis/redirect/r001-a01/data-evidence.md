# Non-code evidence and exact boundaries

All offsets include the iNES header. These are Static proposals only. `combined-data-proposals.json` provides exact intervals; `noncode-block-inventory.json` links full local hex inventories. No bytes or internal state are publication deliverables.

## Independent container constraints

`column-containers.json` and `resource-structures.py` establish seven column containers. The known DF6F..E05C consumer computes a24-byte stride, reads22 tile bytes at offset2, and combines six attribute bytes per four columns. Each container has a five-byte prefix, then an encoded attribute origin. The header's first byte times32, the encoded-origin displacement `(attribute - column_base - 2)/24`, the six-byte attribute extent and the independently established next object all agree:

| PRG register | Header CPU | Columns | Attribute origin | Exact end CPU |
|---|---|---:|---|---|
|3|800A|128|8C11|8CD1|
|4|800A|192|9211|9331|
|4|9331|192|A538|A658|
|4|A658|64|AC5F|ACBF|
|4|ACBF|128|B8C6|B986|
|5|9831|128|A438|A4F8|
|6|ADB0|128|B9B7|BA77|

The four bank4 containers tile the region exactly up to the accepted B986 resource trampoline. Bank3 ends at its installed sprite palette8CD1; bank5 ends at the existing FF suffixA4F8. Bank6 begins exactly after the accepted final nametable atADB0 and ends at the FF suffixBA77. These independent constraints establish non-code storage without requiring every possible column to be naturally selected. The four zero bytes preceding bank4's first header are generic reserved data; their specific purpose is not claimed.

`sprite-structures.json` and `sprite-structures.py` validate eight directories installed by scene initializers: car801A (118 entries), river801A (60), four foot directories87CD/8BE4/8FFB/9412 (91 each), and presentation8CE1/8FBC (44/31). Every pointer agrees with the exact previous record endpoint; every six-byte header has `tile_count = columns*rows`; no record issue occurred. The renderer E5C0/E65E independently supplies that header/grid interpretation. Four foot directories tile exactly to9829, followed by the four known bank-selection bytes before982D code. Presentation containers, palettes and directories tile its entire800A..918B prefix. No tile identity or unseen sprite usage is claimed.

## Audio contracts and generic music/sample storage

The C028 dispatcher reads27 handler words C16D..C1A3. Preset entry stubs select0..26, and C04C reads eight-byte records C2F0..C3C8; this exact boundary meets the music engine. The first four preset bytes initialize APU registers, byte4 selects the channel and byte5 is duration. Reserved fields are not assigned invented meanings. Six pitch-effect words C474..C480 meet the first pitch helper. C4E4/C4F4 modulation consumers select16/8 offsets; C7A3..C823 contains64 descending period words including the terminal zero. Generic Data suffices without recovering an original waveform or note-table generator.

`music-instrument-directory.json` verifies18 envelope pointers at bank5:800A,18 control bytes and18 envelope lengths. Every adjacent envelope pointer equals the preceding pointer plus its declared length. The remaining pre9831 music storage has repeated envelope, order, pattern and event encodings consistent with the known C5FA..C710 consumers. Its complete song/pattern schema is unresolved, so the proposal is generic non-code beyond the proven directory. The separate9831 column container has the exact bounds above.

`dmc-descriptors.json` records eight four-byte descriptors consumed by C775. Their NES DMC origins and lengths cover C880..DD81 as adjoining sample intervals. Hardware64-byte start alignment and16*n+1 lengths explain one-byte overlaps between neighboring samples; the first sample also includes the last four descriptor bytes. Those overlaps are not rejected as malformed source layout. AA/55/FF-dominated packed sample content and the known descriptor/consumer mechanics support non-code classification through DD83. StartMusic independently reads the seven tempo bytes DD83..DD8A; DD8A is known executable code. No original sample compressor is inferred.

Bank4 spawn storage B98C..BFA8 has monotone column streams, repeated type/flag/position fields, nine parallel stream origins read from BF37..BF59 by F449 and type-to-animation reads at BF5A by F4A4. Exact extent of every original field stream remains unresolved. Generic Data follows inspection of those consumers, patterns and the B98C trampoline/BFA8 FF boundaries; no semantic table extent is forced.

## Metadata, text and small arrays

Car/river/foot prefixes outside the proven sprite structures contain dense repeated flag, geometry, position, sentinel and handler-pointer arrays. Known consumers address them throughout their respective scene banks. They were inspected with local bytes and neighboring code before proposing generic Data. No arbitrary routine target was invented from these bytes. Car update/contact/projectile and the later group dispatcher have separate table/handler artifacts; selector zero and unused array-prefix bytes are not treated as valid code targets.

Presentation story and credits storage is split at the newly validated A437 initializer; it is not classified to the end of the old raw gap. Known credits installation and row consumers support the encoded text/control content. Color-presentation sequence data9909..9947 contains21 selectors,21 durations and ten pointer words. News data A4B0..A4D2 contains24 selectors and five words. Progress data AD6D..ADB1 contains coordinate/state bytes and SIX handler words at ADA5; ADB1 is a referenced RTS and ADB2 starts real code.

`presentation-title-text-records.json` concerns data, not dispatch targets. AB21 bounds a fifteen-word index domain. Those words point at fifteen26-byte row records ABA7..AD2D: a PPU address followed by24 tile bytes. The records have valid20xx..22xx PPU destinations and exact26-byte spacing. The following AD2D..AD6D region is palette/glyph data, including ascending glyph IDs23..2C atAD60. The earlier apparent seventh progress word combined RTS/LDA bytes intoAD60; `excluded-candidates.json` localizes and rejects its two-byte unofficial decode at physicalED70. No descendants or map edits resulted.

Fixed text F001..F312 has message words and length-prefixed strings read by ECDD, animation patterns read through F267, and glyph translation atF2B7. Physical39431..39439 is specifically two four-byte foot message-ID/style arrays at CPU99F7/99FB, selected by `(progress+1)&3`; it is not a CHR table. The13 CHR1 values F356..F363 instead belong to the already proven13-screen resource domain. HUD decoration arrays EB94/EBA4 have sixteen entries each. Sprite flips E5A3/E5A7/E5AB have four entries each. Column masks E05D have four entries. Other listed arithmetic and motion arrays retain generic roles where their complete semantics or finite domains remain unresolved.

Seven six-byte16KiB bank-tail copies exactly match the validated FEF0/8000/FFF5 vector words. Physical131078..131082 is a uniform four-byte FF suffix immediately before the actual fixed vectors. The isolated E871 zero lies between two established44-byte scene arrays; its allocation purpose is unresolved but its storage role is data. These are structural data claims, not execution aliases or natural selection claims.

## Conflicts and limits

The combined data interval set has no overlap with the accepted map or the corrected code proposal. All old unknown intervals receive explicit split dispositions in `unknown-dispositions.json`; no whole gap is accepted merely because export retained it as bytes. Generic Data proposals deliberately do not require complete game meaning, original generator, live caller or natural reachability. Independent disassembly review can narrow or reject any proposal with conflicting primary evidence.
