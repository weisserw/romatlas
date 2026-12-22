# Round 2 final editorial review

Pass-002 map and state match the frozen C2 inputs byte for byte. Retained the [C2 inventory](review.json) after [R2](../analysis/redirect/r2/review.md). The 291 units partition their 60 ranges and cover 40,976 bytes. Each source location identifies the corresponding label with an introductory comment. All JSR targets have units. No pending range or missing entry found.

Checked symbol definitions for address suffixes, memory operands for numeric addresses and comment lines for duplication. The controller pairs use a two-byte stride, which explains why [port two](source/game.asm#L2982) is accessed through the first pair's names. The only remaining numeric vector word points four bytes into [SampleLengths](source/game.asm#L11880) at CPU $FFF0 in PRG 3. Changed the word to SampleLengths+4 and clarified the comment. No handler implied.

Checked longer routine introductions for the mechanism behind their results, including [pause and drawing](source/game.asm#L1697) and [weapon motion](source/game.asm#L10407). Checked format notes for the large data blocks, including screen record flags and DMC units. The [comparison loop](source/game.asm#L6463) distinguishes the reachable NOP from the skipped data pair. Its original purpose, exact sample boundaries, sound combinations, art identities and an alternate retreat caller remain [open](uncertainties.md). No structural change or deferred editorial work.

[Audit](audit.json) passed with a fresh [byte-identical rebuild](verification.json). Checked the refreshed [reading copy](reading-after.asm) against the source body. [Pre-edit verification](../analysis/c2-verification.json) retained.
