# Pass-003 open questions

[Prior review](../analysis/round-1/commentary/uncertainties.md) and [pass-003 checks](../analysis/d2/review.md) explain the change in evidence. The ordinary play pair [14,0,1,15] resolves the screen, channel, post and glyph calls. The loading NMI uses pair 6/7. [Speech](source/game.asm#L13630) selects token words in pair 10/11. [Audio](source/game.asm#L12431) dispatches through 26 words, with a smaller domain on the effect path. The RAM entry is shared by the [bootstrap](source/game.asm#L9039) and [patched mask](source/game.asm#L14544) on separate paths. Copy and patch operations support those associations. None implies that all stored fragments run.

## Redirect

* Four single $60 bytes remain ambiguous. Check [file 218D](source/game.asm#L4564), [3DEB](source/game.asm#L6492), [CF1F](source/game.asm#L11511) and [1897C](source/game.asm#L14551) for biased vectors, synthetic returns or an independent data layout constraint. The earlier direct closure and literal search found no entry. Compare the paired effect table where branches actually reach an adjacent return. Mere adjacency does not distinguish an unused return from data.
* [File 1E00F and 10](source/game.asm#L711) and [400F and 1E010](source/game.asm#L6890) supply two split instructions under [14,0,1,15]. The [two adjacent file bytes](source/game.asm#L20692) occupy different CPU slots. See [NES-02](../analysis/toolkit-issues.md). Reconsider only with independent supported views or a faithful representation.

Retain uncertainty about precise target awards and effect identities, whether the separate packing routine could write its output on the board, and the original purpose of repeated bank tails. [Consumer and pattern review](../analysis/redirect/r1/notes.md) supports the mechanical descriptions. Some mixed streams, short ramps and repeated patterns lack exact internal boundaries.
