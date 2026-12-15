# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 current-source review complete

Prepared and checked the frozen comparison against the unchanged current map and state. Reviewed all 181 scaffold entries and 507 units in [review.json](review.json). The 421 code units cover 24,256 bytes in PRG 9, 13, 14 and 15, including the call spanning the fixed-bank boundary. The other 86 units cover named data structures across the header, PRG and CHR. Fill, generic tails and the single unknown have direct source notes. No classified source ranges remain deferred.

[The assembly](source/game.asm) distinguishes the overlapping audio and gameplay windows. All seven selector tables and the three vectors use named word destinations. Examples include UpdateAudio and TickBankedAudio, ExpandColumn and OverlayTerrain, AimPursuer's two height sources, HitAlongPath's contact tests and TickDialogue's outcome-dependent script choice. Arithmetic, terrain probes, contact tests, flight and script decoding use aliases for shared temporary fields. Direction, slot, bank and transfer operands identify their roles. The first coherent build and subsequent edits rebuilt identically. A preparation error from conflicting CPU and file labels was resolved by distinct CPU aliases before verification.

The [final verification](verification.json) passed byte-identically for source SHA-256 6faea81c6a0c464a18493a89422b2ec86e10fcb3497e1686f42b1f704b11de95. Refreshed [reading-after.asm](reading-after.asm). Checked source locations and coverage of code ranges across the reviewed units. Final editorial audit remains pending. See [uncertainties](uncertainties.md) for $1CD71, stage tails, cue boundaries and tentative actor meanings. No toolkit issues found.

## Round 1 · final editorial acceptance

Rechecked the unchanged pass-001 map and state against both frozen copies. Preserved the [source used by redirect](../analysis/c1/before-acceptance/game.asm), its review and its verification. The [redirect handoff](../analysis/redirect/r1-cd61/handoff.md) remains intact. Its line references still apply. The [current source](source/game.asm) explains why the isolated $60 remains unknown. The contact and direction paths, audio bank restoration, fixed-bank crossing, seven handler tables, vector destinations and scratch aliases received targeted checks.

Separated ItemPositions and ExpiryMarkerCells from their dispatch words in the inventory. Clarified the zero-height item fallback, the uncertain trailing zeros, the terrain pointer's reuse as a nibble index, and the high-nibble destination one byte before the tile buffer. Replaced duplicate selector commentary with local mechanics and disambiguated two return labels.

[Final audit](audit.json) passed for 181 scaffold entries and 509 reviewed units, including 421 code units. The [fresh verification](verification.json) was byte-identical and the [reading copy](reading-after.asm) was refreshed. Final game.asm SHA-256 is 75bc7f638724d9b0c626319965f0f5786d06e31cb3ecbd012af5a22f666a8c3a. No pending editorial ranges. [One structural byte remains unresolved](uncertainties.md). No toolkit issues found.
