# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 batch 1. Frozen pass-001 prepared and verified. Reviewed header, CHR, room pair 4/5, fixed pair 14/15 (12,139 code bytes), including inline dispatch, stack-page video, sprite contact, raster sequencing, camera streaming and mode transitions. Initial cross-bank symbols pending switched code. Work indexed by pair (8 KiB bank divided by two) in analysis/editor. Source SHA-256 d2734afb0f4d7e8623639adb9e5273240aaf780b8fce1551e061befc4ce187b5 verified byte-identical. Remaining physical ranges [16,32784), [49168,114704). Revisit register aliases and names in all banks after switched code review.

Batch two verified byte-identical, SHA-256 f8565840fa867970e05081a317ead1a6e161316c4c0897b5c1abcbaf62fc151a for game.asm. Added sound pair 12/13 (3,372 code bytes) and shared synthesis fields, command and event stream layouts and channel-specific paths. Questions C1-Voice, C1-Mode and C1-Returns in uncertainties.md. Remaining [16,32784), [49168,98320), shared symbol pass and reading review.

Batch three verified byte-identical, game.asm SHA-256 732883a3d3d0ad8e33e74b90aa79aa610d0be1dd705cdbc65c549a551be751ab. Menu pair 2/3, including direct screen decompression, character and dictionary expansion, park, ticket arithmetic and credits. Remaining [16,16400), [49168,98320), shared symbols and reading copy review.

Batch four verified byte-identical, game.asm SHA-256 31e091448dba4e720ea4ec21faf0ea4c0b70133e9d635cd526a56d0e5bc346bc. Train pair 6/7, HUD, decimal awards and metasprite records and clipping reviewed. Corrected clock interpretation across fixed code using packed countdown reader. Remaining [16,16400), [65552,98320), shared symbol and reading review.

Batch five verified byte-identical, game.asm SHA-256 e108f6b6a99ba877a85e72917dddadce0437b2e2455fcc426d124d5c592dd91a. Castle pair 0/1, including normal and inverted collision, four-byte doorway destinations and support recoil. Questions C1-Vertical and C1-Step recorded. Remaining [65552,98320), all shared symbol pass and reading review.

Batch six verified byte-identical, game.asm SHA-256 e6ea54e50d62c98c3a6ec20723933d3c560a8dd79b943ab2e8cb3a2322a66c33. Ride pair 8/9, including track sampling, bumper friction and reflection, raft surface profiles and finale. Remaining [81936,98320) (13,557 code bytes), shared symbol and reading review.

Batch seven verified byte-identical, game.asm SHA-256 90e33007a013cb7cebd133aa936b009c2177955110a47e16f59a1888f4b105b4. Actor pair 10/11, including steering, collision and rollback, spawn buckets, wheel and duel handlers. No untouched physical ranges remain. Final symbol and alias refinement, inventory checks and reading review still in progress.

## Round 1 handoff on pass-001

Current-source readability complete. Reviewed all 25,682 instructions (58,572 code bytes), all 203,567 data and image bytes including the header and CHR, and the boundaries of ten unresolved intervals (21 bytes). All 1,721 physical entries are reviewed. The 2,978 unit records in review.json include continuations split at scaffold boundaries. Effective PRG context follows the code views. No unreviewed source remains. The final editorial gate is still pending.

The integration pass distinguished scene-specific uses of shared RAM, including actor scratch during vehicle collisions, sprite pointers and clipping, strip attribute packing, terrain samples and gate timing. Added controller, state, mode and ride constants, explicit dispatch and IRQ words, and small local data blocks. Branch operands and memory references use names. Repeated fields in actor arrays retain their slot displacements. The larger graphics, sample, room and event blocks remain local binary references. Notes distinguish interpreted parts and uncertain internal layouts. Access patterns, adjacent data and consumers were checked before retaining generic tails.

Reading checks below give game.asm lines. The refreshed reading-after.asm adds two lines at the top.

- DrawMenuScreen 4355 selects the CPU or CHR source. ReadScreenAddress and DecodeScreenRun show address byte order, sentinels, run types and pointer advancement.
- ExpandSprite 10943 traces the one-based and ride-specific lists into direct or shared layouts, replacement tiles, signed clipping and OAM stride. Review exposed local pointer aliases hidden by rectangle names. Those now distinguish layout and tile pointers.
- TickCartPath 12082 selects route and segment, then reads a separate endpoint record. UpdateChainAngle 22661 distributes the radial interval over four links and reverses at the bounds.
- QuantizeDirection 24088 builds signed buckets from common shifts. TestNeighbor 24181 through ValidateCarPush 24424 traces page-corrected distances, velocity exchange, the player exception and terrain rejection. Both saved positions and the velocity restored to the other slot are named.
- CalculateGate 29963 splits a word product across nibbles. DrainVideoQueue 31413 switches stack pointers for literal, repeated, counted and sparse transfers. QueueStripColumn 32239 and PackStripColors 32355 show the producer, tile halves, two-bit selectors, row and side ordering. VerticalBlank 38798 ties display suppression, queue consumption, raster arming and next-frame production together.

No incoming leads. See [uncertainties](uncertainties.md) for C1-Vertical, C1-Voice, C1-Mode, C1-Returns, C1-Duel, C1-Probe and C1-Step. The first six cover all ten physical gaps listed in [analysis progress](../analysis/progress.md). C1-Step concerns behavior within classified code. No evidence change, reclassification, new runtime claim or deferred readability range. Intermediate static interpretations may change with better evidence. No toolkit issues found, see [report](../analysis/toolkit-issues.md).

Fresh commentary.py verify returned byte_identical true for ROM SHA-256 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319, source game.asm SHA-256 e9d8470a1c957a708487a84b72498cd214139b590a63940111218117453a6e95. commentary.py read refreshed [reading-after.asm](reading-after.asm) successfully. Final acceptance audit was reserved. About 19 GiB free, 11 MiB commentary and 384 KiB of local editing records.
