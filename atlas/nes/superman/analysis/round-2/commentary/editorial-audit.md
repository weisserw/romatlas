# Final editorial review · pass-002

The [round 2 inventory](review.json) includes both explained unknowns. Reused the [round 1 review](../analysis/round-1/commentary/progress.md) for unchanged dependencies. [Round 2](progress.md) covers the displaced engine, corrected inline screens and updated callers. Source hash 06d899df6c565b6009f919e372418b069cc185c70bfcc9d7ab1dad742a9c436a.

Checked the [reading copy](reading-after.asm) against the instructions. SubmitPassword distinguishes the fixed delay from the wrapping input timeout. ReadFrameTriple and UnpackFrameMotion separate sprite, sign-magnitude axes and duration, including negative zero. OldDecodeScreen advances past the stacked operand and distinguishes escaped FF from the terminator. OldEmitTile tests before advancing the count and mirrors 64 bytes. EmitScreenByte increments first and mirrors 63. The earlier off-by-one explanation was corrected in round 1.

OldLoopToken saves a four-byte restart frame and tests the incremented iteration for equality, explaining the zero-limit wrap. OldQuantize documents the skipped assignment and row eight for zero through nine. CopyRecordMenu checks two flag bits and steps eleven records by eight. Displaced service names describe the old layout. The two isolated bytes remain explicitly uncertain in source, consistent with the [rejection review](../analysis/redirect/r2-adjacency/handoff.md).

Checked definitions for address-derived suffixes and instructions for unbound numeric absolute and zero-page operands. No outstanding naming or explanation defect identified. Actor identities, some data roles and historical reachability remain uncertain. [Inventory and rebuild audit](audit.json) concerns editorial coverage and fidelity only.
