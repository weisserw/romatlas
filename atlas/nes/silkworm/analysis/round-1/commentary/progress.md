# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

The initial pending status above is historical. Reviewed all 948 physical entries across the 262160-byte image. [Inventory](review.json) records 1376 units including fragments across observation boundaries. All 685 code ranges, 219 data ranges, 32 image ranges and one text range have source coverage. Eleven additional ranges retain their unclassified status and explanations. No classified intervals deferred. No lead IDs consumed or produced.

[Buildable listing](source/game.asm) has 2732 labels and uses 660 definitions from [symbols](source/symbols.inc). Named direct operands, branch destinations, return addresses, dispatch words and context-sensitive aliases replace generated region and numeric target references. Small literal counts, deltas, coordinates and values without a stronger name remain numeric. Examples include the arena resume contract at line 956, the audio parser at 5250, inline actor movement at 9848, the frame dispatch at 17592 and wave pointer construction at 18779. The source distinguishes alternate storage from active handler names. Review included bank-specific direct consumers and repeated resource shapes against the R1 ledger, plus checks of symbol use and branch destinations across the complete listing.

[Fresh verification](verification.json) passed byte-identically after the final edits. [Reading copy](reading-after.asm) refreshed after verification. Both frozen map/state comparisons match pass-001. The [open questions](uncertainties.md) concern semantics and the 39 residual bytes. Full classification and the final editorial audit remain separate and pending. Preserve the source and inventory as the authoritative reviewed copy. Local analysis/comment files record this pass’s one-time transformations against the initial baseline only.
