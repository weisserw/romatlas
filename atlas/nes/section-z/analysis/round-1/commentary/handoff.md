# Round 1 · pass-001 · ready for redirect

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

[Readable source](source/game.asm) · [reading copy](reading-after.asm) · [review](review.json) · [verification](verification.json) · [review scope](progress.md) · [redirect questions](uncertainties.md) · [prior pass](../analysis/pass1/handoff.md)

All 1,031 scaffold records reviewed, 1,430 distinct units. Covered the full 26,918 code bytes and 104,163 classified non-code bytes. Added explanatory boundaries for all seven unknown bytes. The input, state and portable map are unchanged. Fresh byte-identical verification passed and the reading copy was regenerated. Final editorial audit pending. No outstanding current-source range or naming backlog.

Examples include [controller playback](source/game.asm#L19523), [actor dispatch](source/game.asm#L14001), [map collision extraction](source/game.asm#L18273), [inline dispatch](source/game.asm#L17629) and [display stream returns](source/game.asm#L16273). Exact tracker and area resource subdivisions, several scratch-dependent actor decisions and disk-era services remain uncertain. No additional gameplay routes were run.

**Redirect should examine** C1-Stack at file $1F553–1F577, fixed $F543–F567, where the ledger describes stack code but the map says data. The loop resets X and does not advance Y. Test the structural claim separately from operational correctness. For P1-Tail, the first disk display pointer to $EFFF would consume the complete one-byte negative terminator at file $1F00F without looking into the jump table. Review this independently of the interrupted continuation at $1EFFB–1EFFE. P1-RTS at $19F09 and $1C018 still lacks a discriminating explanation. See the linked questions for bounded checks. No structural edits made.

[Toolkit issues](../analysis/toolkit-issues.md) retains one confirmed input bug, NES-01. Full buttons arrays are the workaround. No new issues or blockers.
