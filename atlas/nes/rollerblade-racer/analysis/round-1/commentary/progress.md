# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current-source readability complete

The [source](source/game.asm) covers 13,542 classified code bytes and 248,606 classified non-code bytes, with local boundary notes on all 12 unknown bytes. [Review](review.json) records all 704 physical entries and 879 unit records including fragments across provenance boundaries. Checked source references and code unit lengths. No classified range deferred. Editorial audit remains pending.

Named direct targets, actor fields, controller masks, hardware and RAM state, script commands and continuations. Explained sprite clipping, the shared axis entry, inline arguments and stack unwinding, course wrapping and attribute nibble selection, score arithmetic, sequencer recursion and interrupt bank restoration. The first-round working scripts and notes here document this baseline only. Preserve the edited source directly when carrying to a new round.

[Fresh verification](verification.json) was byte-identical to ROM SHA-256 440114f98924abd84c82109b9ae90e26e854e1185b414a00f0e044bcc83aad99, source SHA-256 21796e29d02736e633b4a07198c0a9dc43c334a546c9324d0d5196ecb63afc49. [Reading copy](reading-after.asm) refreshed. Both frozen inputs match the active map and state. No new execution or reachability claims. [Open questions](uncertainties.md) carry to redirect. [Toolkit report](../analysis/toolkit-issues.md) • no toolkit issues found.
