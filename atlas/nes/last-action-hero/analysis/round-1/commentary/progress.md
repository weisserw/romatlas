# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one, pass-001

Reviewed all 805 regions, including 593 code ranges and 97 unresolved spans. The 864 unit records split named routines and structures across the original boundaries. The 311 named code entries cover the current paths through scene, stage, object, audio, display and interrupt handling. The local names include distinguishes hardware access, slot and OAM indexing, stage-local aliases, and CPU table bases. Unknown table extents remain open. See uncertainties.md for bank-sensitive dispatch, data consumers and follow-up checks. The original first-round editing scripts and notes are tied to this baseline and should not be applied over subsequent edits.

The initial assembly attempt found a missing mapper write alias for the same CPU address used for sound data. Separating read and write names fixed it. Fresh commentary verify passed byte-identically after edits, and read refreshed reading-after.asm. Source hash cfb733ebb17e4258cc7dc63001f2243f2a520309f3c2add848dd243e513ef91f for game.asm. No classified readability ranges deferred. Final editorial acceptance remains pending.
