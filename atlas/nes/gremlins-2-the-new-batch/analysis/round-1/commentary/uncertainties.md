# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

[Pass evidence and donor ranges](../analysis/pass1/notes.md) remain the structural record. All intervals here are physical hexadecimal bytes with an exclusive end. The files below are local reading aids.

* [9A9F–9C10](source/game.asm#L6645) and [9E12–9E80](source/game.asm#L6926) overlap partial copies of actor logic from bank three. The [sequence limits](source/game.asm#L3115) exclude $33 as a regular last page. [The final update word](source/game.asm#L4969) alone cannot establish an entry. [The ending hold](source/game.asm#L6172) loads picture $33 directly, followed by a permanent wait. Test the complete copied instruction spans separately from the broken initial bytes and the displaced calls.
* [FB25–FE80](source/game.asm#L7895) includes the [scene split handler family](source/game.asm#L6656) starting at file FC10, between two truncated actor sequences. Check whether its dispatcher, five words, IRQ arms, delay and data planes each retain their local contracts. Mapper visibility during interrupts is a separate question.
* [17DD0–17E4C](source/game.asm#L15697) matches the tail of [the contact pass](source/game.asm#L12175). Compare local branches and the two nested list cursors independently of the missing instruction prefix and broken loop back.
* [1E033–1E036](source/game.asm#L21052) may jump to [slot cleanup](source/game.asm#L20842). Compare other cleanup tails and X preconditions. The preceding return provides no fallthrough.
* Closing sequence four includes [fourteen text pages](source/game.asm#L6491) at scene page $27 before the final hold on page $28. The glyph content and actual player-visible credits need visual confirmation. Watch scene page, text index and hold at RAM $30, $38 and $3B, and distinguish the final picture load from scene dispatch.
* Actor names describe behavior where identity is uncertain. Shared scratch and overlapping scene fields have local aliases. Some lookup bases are deliberately biased for nonzero indices. Asset boundaries inside the large grids, individual sound sequences, sample interpretations and exact tile uses remain tentative. These limits do not change the classified ranges.
