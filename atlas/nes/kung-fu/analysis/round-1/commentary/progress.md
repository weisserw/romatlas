# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C1, round 1, pass-001b

Current-source readability complete. All 60 scaffold ranges reviewed, including the unknown pair. The 291 units in [review.json](review.json) span all 40,976 bytes. The underlying map still has 17,435 code bytes, 23,539 data and image bytes and two unknown bytes. No classified ranges deferred. Final editorial acceptance remains pending.

[Source](source/game.asm) now uses named control targets, dispatch words, RAM fields, scratch aliases, hardware registers, masks and data lookup bases. Examples include [frame scheduling](source/game.asm#L984), [sprite priority](source/game.asm#L2054), [strike tests](source/game.asm#L7475), [returning weapons](source/game.asm#L10407) and [DMC sequence playback](source/game.asm#L11506). Fixed NROM [0,1,2,3] throughout. The review used D1's structural evidence, gameplay record, direct consumers and control flow. No additional runtime or reachability claims.

Final [verification](verification.json) passed byte-identical after the scratch alias review. [Reading copy](reading-after.asm) refreshed and checked against the complete assembly body. Review locations checked against labels. See [uncertainties](uncertainties.md) for C1-gap and semantic limits. No toolkit issues found. [Issue report](../analysis/toolkit-issues.md).
