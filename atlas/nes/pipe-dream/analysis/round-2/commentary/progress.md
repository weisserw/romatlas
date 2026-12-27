# Round 2 commentary • pass-002

Current-source readability complete. The previous map and state changed together. [Round 1](../analysis/round-1/commentary/) preserves the original commentary. The fresh baseline and phase1-state both match map and state at SHA-256 14ca5407dfcb208371b64c57aa43c436fcf00f4d57241d0be2f45e16744807f7.

Reconciled all 8,351 instruction starts against both generated listings, preserving prior prose and labels across observation splits. The [initial migration](../analysis/carry2.py) predates final hand edits. All 507 [inventory entries](review.json) reviewed including the unknown. Checked 346 distinct units in 686 contiguous records for boundaries, label locations and fixed PRG context. No readability ranges deferred.

[Source](source/game.asm) now groups the 24 decimal weights bytes at physical [59A4,59BC), uses relative plane aliases and explains the forced return to BeginDigit. PauseSequenceMasks and specialMode now explain activation, freeze, release, placement timing and distance checks. Observation headings reflect 7,519 bytes including 3,607 recorded only with state edits. See [limits](uncertainties.md).

Both post-migration builds matched the input byte for byte. [Final verification](verification.json) SHA-256 88dccbec4016e8462ff18b8af4c7b0461b9c11df2357d07c8c4f67634394f569. [Reading copy](reading-after.asm) refreshed. Editorial audit reserved for acceptance.

## Final editorial acceptance

[Editorial review](editorial-audit.md) completed after redirect r2. [Audit](audit.json) passed, reading copy refreshed and rebuild byte-identical. No outstanding editorial items. The structural gap remains.
