# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 • pass-002

Both structural files changed from round 1. Preserved [complete prior commentary](../analysis/round-1/commentary/) before preparing this baseline. Compared both generated listings and physical intervals, then remapped prior source locations and reviewed changed boundaries, contexts and dependent comments. [Review](review.json) covers all 865 classified regions and eight explained gaps, with 1,095 unit records including provenance splits. No deferred classified ranges. Editorial audit pending.

[Source](source/game.asm) explains the two overlapping mode commands, corrects both attack paths and names the copied code, interrupted older startup and damaged PRG writer. No established call is implied for the extra return, interrupt stubs or jump runs. See [uncertainties](uncertainties.md).

The initial rebuild caught a redundant raw byte following DieReturn. Removed that duplicate from the edited source. Fresh [verification](verification.json) confirms byte identity, source SHA-256 9c0b162544b15237662c63d7171cc7cf02a9206cdb57accaf14af4508b38e9cc. [Reading copy](reading-after.asm) refreshed. The pass-specific helper in analysis/comment2.py reconstructs from the prior snapshot and would overwrite later source edits.
