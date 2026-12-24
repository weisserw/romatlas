# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 3 • pass-003

Map and state changed from c5ef18a4 to bbc0708c. Preserved the entire old commentary tree in ../analysis/round-2/commentary before preparing the byte-identical baseline. The local changes.py, base.py and migrate.py document the one-time migration. Rerunning would overwrite subsequent edits.

All 1,466 regions and 2,650 units reviewed, including the three explained singletons. No classified ranges deferred. Matched ROM bytes, physical boundaries, evidence and views, retaining 1,389 unchanged spans and rechecking the 77 current spans affected by the new map. Checked 29,620 PRG mnemonics in physical order, unit starts, full partitions, source locations and contexts. The 63,039 PRG Code bytes and the 645 bytes of CHR-resident RAM instructions retain separate classifications. See uncertainties.md for limits.

Checked the 14 transfers against ../analysis/d3/check.log, both calls to ReverseDirectionBits, PlayerObjectHandlers index 18, the service 99 restoration and shared lower and upper paths. Added 86 field aliases including ActionFlagSequence, TypeInitialHealth, FrameListLo and ChannelStreamLo. Revised 53 unit explanations across banks, including previously terse sound, menu, video, object and split paths. No lead IDs assigned.

An initial circular alias from the migration substitution was corrected by preserving definitions. Final commentary verify passed byte-identically with ROM SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa and game.asm SHA-256 e40a77a1d12938f112d0147325eab237e5920395d4f8aa8b2d19d6fe53051e74. Refreshed reading-after.asm. Editorial audit remains pending.

## Final editorial review after redirect-003

[Official audit](audit.json) passed for 1,466 regions and 2,659 units with a fresh byte-identical verification and refreshed reading-after.asm. The game.asm SHA-256 is 12b85c0caadf394171705093e135b8d463def5f8c70676564bfe522613c879aa. See [findings](editorial-audit.md) for constant corrections, biased reads, the phase-list directory and additional unit boundaries. The [final rejection review](../analysis/redirect/r3/review.md) retains the three unknown bytes. No classified readability ranges are pending.
