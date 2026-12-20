# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current source complete

Pass-001b. Covered all 574 classified entries and explained all 14 unknown intervals. The 947 unit records represent 630 distinct names split at region boundaries. All 35,917 code bytes are accounted for by their unit spans. No classified ranges deferred. Reviewed code, indexed consumers, descriptor callbacks, stage and scene records against analysis/map1.py, analysis/graph.py and the local bytes. Names follow physical bank context. In particular the transfer at file $15001 enters the bank 7 stage helper after register 7 selection. An early symbolic conversion treated it as the following physical bank and failed verification. Corrected that address and checked all direct targets. MultiplyHigh and ScaleStageChoice identify the eight bit positions separately. PlayHitCue handles the impacting shot on pass one.

[Verification](round1-verification.json) matched the original hash and [reading copy](reading-after.asm) was refreshed. Retain source/symbols.inc with the assembly. Inventory and prose used scripted cross-reference processing plus manual interpretation. Some names are deliberately mechanical and branches can share destinations. Editorial audit pending. See [uncertainties](uncertainties.md). No structural map edits.
