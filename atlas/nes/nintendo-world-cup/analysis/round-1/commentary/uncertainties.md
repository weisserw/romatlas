# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect questions

Physical offsets below include the header. CPU references use consecutive PRG pairs in slots 0 and 1, with 14 and 15 fixed.

- [Pair 6 action dispatch](source/game.asm#L13755) ends at physical $19C92 with a jump through $32. State selects a sequence byte plus handler word at CPU $9CA6. The stack supplies $9C84 so RTS reaches $9C85. Check selector bounds and handler returns against neighboring code. Investigate related word dispatches $8213, $8326, [$8EE1](source/game.asm#L12651) and [$A56E](source/game.asm#L15270) independently.
- [Pair 3 password check](source/game.asm#L8029) compares three digits at a four-byte stride over twelve records from CPU $B082. Inspect physical $F092 and the adjacent bytes for record boundaries. The remaining two digits form a team index. This is static interpretation, not a tested password route.
- [Pair 5 audio](source/game.asm#L10034) combines separate low and high dispatch arrays at CPU $832C and $834A. Follow actual event decoding to constrain the selector before assigning lengths. The RAM write stub and the separate $0700 upload have distinct execution identities.
- [Pair 2 weights](source/game.asm#L1551) use a four-byte pointer and stride descriptor. Packed decimal weights support a draw, but outcomes and exact subtable extents remain uncertain. [Pair 4 sprite records](source/game.asm#L20293) appear to nest set and pose directories. Sheet meanings remain tentative.
- Keep the possible overlapping transfer entry at physical $1C6E4 and [pair mismatch](source/game.asm#L25646) at $1FF65 open. Neither warrants a second overlapping classification from this review. The low-window entry at CPU $BE79 requires the caller’s pair. Game-specific effects of individual plans, contact reactions and launch variants are inferred. Unknown spans have local boundary notes.
