# Pass-002 editorial review

The full [previous review](../analysis/round-1/commentary/editorial-audit.md) remains local. Compared both frozen inputs with their replacements. Physical bounds, labels, contexts and evidence matched for all 711 existing regions. The new generated assembly differs only in comments introducing two one-byte inclusions. Checked identical image, layout and verified prior source digest before carrying edits into this baseline. Reviewed the neighboring transfers, successor selection and [redirect findings](../analysis/redirect/r1/review.md) for both new Data entries. Their manual status conveys no meaning or reachability.

Checked the full scaffold, unit names and source references. Only eight runs of repeated bytes and the two isolated manual values have region notes alone. No discovered routine or structure is pending. Reviewed the longest uninterrupted instruction sequences in the [reading copy](reading-after.asm). These are unrolled display transfers and staged palette lookups. The row and attribute spans, two pattern halves and fixed border bytes are described beside the transfers.

- At 8192–8214 CallActionHook saves the post-word cursor below the synthetic return and ReturnFromHook recovers it to continue dispatch.
- At 19194–19230 SelectUpdates accumulates transfer costs, moving only admitted dirty bits into the pending mask. The table at physical 51568 assigns each pattern 248 and the smallest other transfer 33. Their sum overflows a byte. At 23211–23435 the pattern path therefore skips the later checks and goes straight to FlushColors. Corrected the earlier implication that unprocessed pending bits persist. Named the budget reset consistently with the additions.
- Replaced misleading slot labels in the two base-100 score loops and in the saved delay and display wait. Clarified the zero-counter wrap and the end of the attribute transfer. Checked remaining absolute numeric control destinations against inactive template slots.

No known editorial gap remains. [Open meanings](uncertainties.md) remain distinct from coverage.
