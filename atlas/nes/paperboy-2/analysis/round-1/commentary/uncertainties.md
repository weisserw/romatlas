# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- The two 64-entry vector arrays establish the object types and the distinction between starting an object and replacing its task after contact. Names use type numbers when the exact on-screen actor is unclear. Frame lookup uses indexed pairs, but movement entries can share the table. The source leaves the uncertain splits intact.
- Selectors are 16 KiB UxROM values. The switchable CPU window alone cannot identify a physical asset. Source names for shared zero-page bytes describe common uses with local aliases in individual routines. Scratch values, task parameters and aliased fields do not have one permanent interpretation.
- The map directory, path lookup and pattern upload agree on a counted word list followed by a grid. Exact artwork, the individual route and compressed screen boundaries and the division of feature tables from music data remain partly uncertain. The report palette is supported by the pointer passed to QueuePalette.
- Fixed physical offsets $3CBE2, $3D340 and $3E385 each hold $60. The first two follow unconditional returns and the third follows the tail transfer from ResumeTask. No direct entry is known. The bytes could be unused return instructions or leftover data. Compare stack construction in InstallTaskEntry, saved continuations in SuspendTask and the return adjustment in CallBanked against these exact targets before reconsidering classification. The relevant CPU addresses are $CBD2, $D330 and $E375. A coincidental word or simple decode cannot decide the issue.
