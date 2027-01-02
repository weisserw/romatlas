# Editorial acceptance on pass-002

Reviewed the current local source after [R2](../analysis/redirect-2.md). Frozen map and state still match the current pair at SHA-256 511bb59c3363930fb8b8e8758942417cf67e33b6dc71838437d93669e6a939a3. Editorial scope includes the explained gaps. Classification is incomplete.

## Inventory and reading checks

The 1,392 scaffold records and 2,556 review units each cover all 262,160 bytes without gaps or overlap. Every direct JSR target has a named unit. Inline arguments belong to the wrappers and have separate records. The repeated numeric names denote actual mode slots and physical CHR page numbers. No raw direct memory or branch target remained, and hardware read and write aliases distinguish controller input from the latch. Reviewed the source against the retained C1 and C2 work, including the prior checks of SimulateDescent, AppendRun, ResolveLinkedGroup, CallAcrossBanks, the speed row, sprite skips and chain queue. Assembly lines from the cartridge header onward remain stable.

## Corrections in the reading copy

* At 18502–18513, DecodeRemoval compares the stored extra length with five. AppendRun at 24428 and the inclusive erasure loop establish six cells including the origin.
* At 25895–25924, SaveHitColor records the masked color and filter separately. A still holds the filter at the search call. Zero fails the subsequent nonzero test even after a match. One requires the special shape, so the isolated count used at 22857–22879 remains zero. This is a static consequence of this caller and the two shape tests at 26014–26052. No intent or runtime occurrence inferred. CollectHitColors at 18651 passes the saved color instead.
* The same scan slot holds a packed cell during filtering and the column only on a versus match. At 25947–25961 the caller converts the one-based column to a pixel coordinate. Other revised aliases distinguish restored lock offsets, tile row and column terms, vertical margin, target and part counters, removal state and queued versus stored hit counts. Review summaries follow the corrections.

The [nine unresolved bytes](uncertainties.md) remain literal at the seams evaluated in the [R2 review](../analysis/redirect/r2-placement/review.md). No new entry or layout inferred. Individual artwork, precise subdivisions of some non-code ranges and alternate entry routes remain uncertain. No deferred editorial items. See [audit result](audit.json), [verification](verification.json) and [reading copy](reading-after.asm).
