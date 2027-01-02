# Commentary handoff for pass-002

The entire [pass-001 commentary](../analysis/round-1/commentary/) was preserved before preparation. Both live inputs changed from pass-001. The [frozen map](baseline.json) and [frozen state](phase1-state.json) match their current counterparts at SHA-256 083f36948bd3c6a5daa1214ac40ce1d912018699dc24ad79aed0e2ac9473b38a.

All 871 earlier annotations matched, including evidence and views. The two generated listings differ only by Manual Data comments on five existing single-byte includes. Layout and image match. The [current review](review.json) carries prior credit by physical range, with the five entries reviewed against their new scaffold and [boundary evidence](uncertainties.md). Their unused boundary labels became explicit exception notes. Inventory names describe locations only. No execution view or consumer is inferred.

All 876 entries and 1,067 unit fragments reviewed. Their union covers 131,088 bytes, including 21,220 code and 109,868 non-code bytes. Five count solely by user exception. No readability ranges deferred. The [prior reading checks](../analysis/round-1/commentary/progress.md) retain their line numbers. This pass checked source references across the inventory, binary block notes, symbolic operands and long instruction stretches. Examples in the refreshed [reading copy](reading-after.asm) include the following.

- Lines 4675–4798 show how SpawnWaveActor scales placement by four using two carry corrections and skips the first field. SpawnBase ends before the isolated byte and QueueWaveTransfer starts beyond it.
- Lines 7520–7579 and 7640–7679 connect opening phases to low and high frame bounds, direction reversal and the ten-cycle countdown.
- Lines 8760–8845 clarify duration carry, the rest bypass and how subtraction carry counts release ticks after the product wraps to one byte. Lines 8856–8941 follow pitch through the big-endian period lookup, octave shift and tail write.
- Lines 13194–13317 reserve a queue length, test full runs and defer the unconsumed tag when the budget runs out.

[Verification](verification.json) rebuilt byte-identically after transfer and again after prose edits. ROM SHA-256 2b13af6da7b28566166b5ddd94dca39ce763c28ce7686b9eac25d3b721cb8cc1. The final reading copy was refreshed and compared with pass-001. Editorial acceptance remains pending. [Toolkit report](../analysis/toolkit-issues.md) — no new issues.

## Final acceptance for pass-002

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed for 876 regions and 1,067 unit fragments. The audit rebuilt the current source byte-identically and refreshed the reading copy. Five annotations rely solely on the user exception.
