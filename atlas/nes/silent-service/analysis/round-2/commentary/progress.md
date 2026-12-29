# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass-002 current-source handoff

Both frozen hashes changed. The entire [prior commentary](../analysis/round-1/commentary/) remains intact. Prepared once from the new verified map. Compared both generated listings and physical region identities, lengths, kinds and evidence. Reviewed the 20 changed records and their consumers, retained valid prior reviews elsewhere and refreshed all source references. The [inventory](review.json) covers 131088 bytes across 586 entries (467 code, 99 data, 12 text and 8 image) and 599 named units in 898 pieces. Checked consecutive physical coverage, source locations and first label for every unit. No deferred ranges or unknown bytes. Editorial audit pending.

[Source](source/game.asm) includes shot and bearing directories, image fields, separate row sampling code, convoy and encounter formats, ContactConditions-4 and the full eight seed rows. SightHitList falls through into PanelHitList. WeaponGrid shows the gun and torpedo rows explicitly. Bow and aft names follow the message records and the bow experiment. [Evidence](../analysis/redirect/r1-index/results.md) and [limitations](uncertainties.md). No new runtime or structural claims. The local analysis/carry2.py migration belongs to this checkpoint only and would overwrite later edits.

Both integrated builds matched. Final [verify](verification.json) matched ROM SHA-256 5ed6b9e7d1c6922b9aef3ffd994ae24d03585feb126c506e4d64080e92fe9660 and source SHA-256 639d7feccdcb775d4ebafa70ae87eaeed16310d0900cc8a8b9ac1ed22847ee99. [Reading copy](reading-after.asm) refreshed. No toolkit issues found in the [report](../analysis/toolkit-issues.md).
