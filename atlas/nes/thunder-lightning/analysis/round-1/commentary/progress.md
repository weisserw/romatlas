# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001-motion

Completed the current-source pass. The 701 original ranges are intact, with 2,183 reviewed unit records including splits at original evidence boundaries. This covers all 58,048 code bytes and 105,740 classified non-code bytes, including the header and four pattern banks. Twelve unresolved intervals totaling 68 bytes have local notes and bounded follow-ups in uncertainties.md. There is no deferred classified range. Editorial acceptance remains pending.

The local source uses G-prefixed window identities and per-routine scratch aliases in symbols.inc. Handwritten notes in ../analysis/c1main and c1stage cover the distinct instruction streams and data boundaries. The local editing script applied corresponding edits across duplicate paths. Treat source/ as authoritative going forward.

Reading-copy checks traced selection and digit conversion from source/game.asm:265, round initialization at :2583 and the cross-window stack at :9237 into the loader at :23808. Fresh and saved layouts use different count and durability logic at :23899 and :23989. The play interrupt drains the edit queue at :8584 and restores exposed tile edges and attributes at :8883. The storm uses signed fixed-point rotation at :21793. Audio command dispatch at :6509 leads to independent pitch timing, period adjustments at :7032 and hardware shadow checks at :7162. The review corrected a stray branch expression, split scratch names for screen, effect and bank operations, and clarified shared routines.

Fresh commentary verify returned byte_identical true for all 163,856 bytes after edits. ROM SHA-256 bdb3942aca1a0564ec5180d98e5a912d61ceae7706a54c6299ae174e166e67a8. Source hashes are in ../analysis/c1-verified.json. Commentary read refreshed reading-after.asm. No final audit run.
