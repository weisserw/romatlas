# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source review complete

Prepared once from pass-001. Both frozen JSON files match their active counterparts at d4701b2eea77dc21df2b232f0331a734b768270cca30755f2c0fb319b9f465d2. All 975 classified regions and 59 unknown intervals have [review records](review.json). This covers 23,587 code bytes across 11,444 instructions and 232,813 non-code bytes including the header and CHR. All 5,760 unclassified bytes remain unknown and individually explained. The 1,263 unit records include fragments where structural regions split a routine. No classified source deferred. Final editorial audit remains pending.

[Assembly](source/game.asm) and [definitions](source/symbols.inc) use bank-specific vector names, RAM aliases for the active mode, field and register symbols, named branch destinations and annotated handler words. The review traced the following examples through the refreshed [reading copy](reading-after.asm).

| Source | Reading copy | Followed path |
|---|---|---|
| [Shell queue](source/game.asm#L1037) | [1992](reading-after.asm#L1992) | Twelve addressed rows, sixteen tiles per row, marker and seven-row upload budget |
| [Boss script](source/game.asm#L4021) | [4976](reading-after.asm#L4976) | Visibility, saved frame, token dispatch, repeat operands, cursor commits, child velocities and callbacks |
| [Audio track](source/game.asm#L6391) | [7346](reading-after.asm#L7346) | Channel assignments, note periods, command classes, envelope counters and competing register owners |
| [Row builder](source/game.asm#L12443) | [13398](reading-after.asm#L13398) | Pixel alignment, metatile lookup, paired ring writes, seam replacement and quadrant masks |
| [Boss renderer](source/game.asm#L15964) | [16919](reading-after.asm#L16919) | Banked triplets, pattern reuse, signed piece offsets, reflection, clipping and restoration |
| [Image decoder](source/game.asm#L16499) | [17454](reading-after.asm#L17454) | Four two-bit tags per byte, source-relative references and direct or buffered PPU writes |

Rechecked analogous paths including column updates, actor command streams and mirrored rendering. Corrected temporary names that leaked across modes, signed normalization and the mode-fourteen [pair-three display dispatch](source/game.asm#L8243). Long uninterrupted spans were examined for missing explanation, including unrolled PPU transfers. [Fresh verification](verification.json) returned byte_identical true against a9880bb4dc249b0d191c2e6deea0c61cfb8b52f5e4c86db21f26af354d328cb5. Refreshed reading-after.asm afterward. No final audit run. [Questions and limits](uncertainties.md) include row-writer entries, actor streams, copied code and the alternate course mid-routine call.

The local index, notes, branches, symbols, tables, contexts, descriptions, gaps, refine.py and make.py are pass-specific editing records tied to this baseline. Future changes should preserve and adapt the actual source by physical range. Running the first-pass formatter over later work would discard changes.
