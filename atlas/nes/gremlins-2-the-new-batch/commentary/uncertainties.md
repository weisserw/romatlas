# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2 · pass 002

The [prior questions](../analysis/round-1/commentary/uncertainties.md) were investigated in [redirect](../analysis/redirect/r01/handoff.md) and checked against [pass 002](../analysis/pass2/handoff.md). All five intervals now have static structural support. None of the new instructions was fetched in the recorded windows. File ranges below are hexadecimal with the end excluded.

* [Scene](source/game.asm#L6681) 9A9F–9C10 and [card](source/game.asm#L8195) FB25–FC10 contain detached operands followed by actor logic. The pose call enters an IRQ operand in these banks. The child setup ends before vertical positioning and return. Both [scene](source/game.asm#L7166) and [card](source/game.asm#L8600) burst copies at 9E12–9E80 and FE12–FE80 lack the freeze test and original heading table. No independently supported entry was found.
* The [card split handlers](source/game.asm#L8322) FC10–FE12 retain all five target words and five nine-byte planes. No recorded interrupt establishes bank 7 in the lower window while this mode is enabled.
* The [contact comparison](source/game.asm#L16513) 17DD0–17E4C retains the single-pair exit. The other two loop destinations land in a pose and a different store. The isolated [cleanup jump](source/game.asm#L21937) 1E033–1E036 fits the X-indexed release contract. Its caller remains unknown. The five apparent address matches in the [mask table](source/game.asm#L7315) encode PPU $23E0.
* The [staff text](source/game.asm#L6521), END and [final logo](source/game.asm#L6201) agree with the [assisted observations](../analysis/gameplay.md). The logo loads picture $33 directly. The observations did not cover an uninterrupted playthrough of all text pages.
* Command $FF in the tone and sustain directories points into data. The sample directory instead selects a return. No evidence presently warrants changing the data boundaries. Exact actor identities, internal grid and score boundaries, individual sample use and the scene assignment of every CHR tile remain uncertain.

No open structural lead. Reconsider these conclusions if a new bank-specific entry, indexed consumer or accepted fetch conflicts with them.

### Final audio clarification

[Redirect 2](../analysis/redirect/r02/handoff.md) identified seven sample starts and the overlap at the end of [SampleData](source/game.asm#L22532). Individual audibility, unused indices and exact stream subdivisions remain uncertain. The uniform byte pattern alone says nothing about which bytes are read.
