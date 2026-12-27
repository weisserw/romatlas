# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- The two 64-entry vector arrays establish the object types and the distinction between starting an object and replacing its task after contact. Names use type numbers when the exact on-screen actor is unclear. Frame lookup uses indexed pairs, but movement entries can share the table. The source leaves the uncertain splits intact.
- Selectors are 16 KiB UxROM values. The switchable CPU window alone cannot identify a physical asset. Source names for shared zero-page bytes describe common uses with local aliases in individual routines. Scratch values, task parameters and aliased fields do not have one permanent interpretation.
- The map directory, path lookup and pattern upload agree on a counted word list followed by a grid. Exact artwork, the individual route and compressed screen boundaries and the division of feature tables from music data remain partly uncertain. The report palette is supported by the pointer passed to QueuePalette.
## Round 2

User-authorized generic Data with Manual provenance and zero confidence covers three isolated $60 bytes. Each might be a spare RTS or a literal. Meaning and reachability remain unresolved.

- Bank 30, $3CBE2 ($CBD2) follows [ClearPadHistory](source/game.asm#L20282). The pad loop has already returned.
- Bank 30, $3D340 ($D330) follows [ClearAttributes](source/game.asm#L21417). The grid loop returns before this byte and tile filling begins after it.
- Bank 31, $3E385 ($E375) follows [ResumeTask](source/game.asm#L23886). SelectBank returns on the restored stack. MainLoopInit starts one byte later.

The [prior review](../analysis/redirect/r1-stack/review.md) checked stack producers, adjusted returns, task vectors, nearby indexed accesses and record layouts. None identifies a consumer or a way to enter these positions. Reconsider only if independent evidence supplies such a path or format. No new evidence in this round.
