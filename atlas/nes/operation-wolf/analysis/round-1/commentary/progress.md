# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001

Completed the source pass across the header, all PRG and CHR. [Inventory](review.json) covers all 854 regions with 1,177 contiguous unit fragments representing 646 distinct names. No pending source ranges or unknown bytes. Editorial audit remains pending. The actor banks use Early, Late and Ambush names for separate physical copies. Reviewed all direct targets, stack-skipped sprite words, indirect handlers, mapped data consumers and RAM fields. Corrected ambush branch polarity in results and the previous-page-only landmark test during the final branch review.

[Verification](verification.json) returned byte-identical after the initial edits, branch revisions and final light-table notes. The final source SHA-256 is 707ffb62d42f68ada771973cd5b608a43c403bf3ebc48d61038ff9df8cbcf62d. Refreshed [reading copy](reading-after.asm). The [listing](source/game.asm) is authoritative for subsequent edits. Local first-pass helper inputs under analysis are historical and should not be reapplied over later edits. See [uncertainties](uncertainties.md) for bounds, input and naming limits.
