# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect candidate

Physical [$1C6A2,$1C6B0), fixed PRG 14 at CPU $C692. Check TextControlVectors against the split indexed reads in DecodeTextToken and indirect dispatch at $C6A0. Seven low/high entries select compatible text controls. The static graph walked through $C690 BCS after $C68C BCC and INC, which preserves carry. Neither path reaches these 14 bytes. Check independent entry support and change to data if none. Related static entries to distinguish from ordinary fallthrough include ApplyDirectionVelocity ($ED23) after the forced branch at $ED21 and FirstActionEdge ($F5CE) after complementary branches. Both have local register and transfer contracts, no ordinary fallthrough inferred. Keep map unchanged here.

The [text decoder](source/game.asm#L9701), [cursor update](source/game.asm#L9734), [vector bytes](source/game.asm#L9748) and [indirect jump](source/game.asm#L9761) are the relevant fixed-bank sources. In control order the targets are NextTileRow, SetTextColumn, SetTextRow, SetTextPosition, NextRowAtColumn, RepeatRawTile and TileRunDone. The last also returns immediately. For [ApplyDirectionVelocity](source/game.asm#L15677) the independent contract is an actor slot in X and a direction index for two step tables. [FirstActionEdge](source/game.asm#L17375) consumes the two first-pad button edges and shares the SEC and CLC exits of the adjacent check. These contracts do not establish actual calls.

## Other boundaries

- [Title gap](source/game.asm#L11267), physical [$1D0CA,$1D0CB). The fade callback enters at SplitTitlePatterns and jumps to the pattern writer. No confirmed call to the following RTS or evidence that this byte starts the palette. Test any independent callback address against its caller's stack and bank.
- [Raster gap](source/game.asm#L18856), physical [$1FE9A,$1FEA5). The eleven-byte match with the previous IRQ suffix begins in a store operand. Test an independent aligned entry and matching register restores before treating this as another handler. See [prior investigation](../analysis/investigation.md).
- The irregular tails at $38E8 and $1FEA5 retain the generic data interpretation from the [reference and boundary checks](../analysis/d1/structure.md). Their origins remain uncertain. The first fixed-bank audio block appears to include sequence material, but its final irregular bytes have no established stream attribution.
- The exact individual uses of the CHR graphics pages and the external destination at $5000 remain open. Actor names describe the fields consumed by movement, collision and drawing. Most individual enemy identities and the names of music and effects have no independent confirmation. The [noise effect pitch command](source/game.asm#L8771) really jumps into the music noise advance path. Whether the command is used is unclear.
