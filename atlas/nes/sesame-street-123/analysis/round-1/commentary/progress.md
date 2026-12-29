# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001b current source reviewed

[Source](source/game.asm), [reading copy](reading-after.asm), [review inventory](review.json), [verification](verification.json), [redirect questions](uncertainties.md).

Reviewed the entire physical file [0,65552), including the header, four fixed PRG banks in CPU order 0/1/2/3, eight 4 KiB CHR pages and the skipped four-byte interval. All 344 scaffold entries now have source locations, with 671 logical units in 793 fragments split at physical boundaries. No deferred readability ranges. The source contains 1,459 labels and 465 definitions. RAM aliases distinguish the same storage used as counting records, matching grids, stars and generated code. Directional loops, vectors, stacked returns and data accesses use symbolic operands. Examples include [line interpolation](source/game.asm#L9822), [the generated writer](source/game.asm#L13092), [sound scheduling](source/game.asm#L14265) and [CHR lists and grids](source/game.asm#L16454).

The initial integrated assembly and the RAM alias revision both verified byte-identical after removing an invalid duplicate definition during assembly. The final CHR refinement passed a fresh commentary.py verify and read. Input and rebuilt SHA256 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793. Source SHA256 552d0aff6c9e08c7aa9faec67601f6c96dd5a96685efcc2d3c7278e8ea9afd1a. The frozen map and state still equal the current files byte for byte. The source is the maintained copy. Round-one analysis scripts retain the initial investigation and edits only.

Classification remains 65,548 of 65,552. [The skipped title sequence](source/game.asm#L16055) remains unknown. Redirect should also check [the probable callback boundary](source/game.asm#L11478) and the CHR consumers detailed in uncertainties.md. Historical structural annotations in the scaffold remain intact. No additional runtime coverage claimed. Final editorial acceptance pending. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
