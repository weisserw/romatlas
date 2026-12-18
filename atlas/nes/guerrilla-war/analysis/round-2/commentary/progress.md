# Commentary progress

## Round 2 · pass-002

Current-source readability complete. All 661 [scaffold entries](review.json) have source locations checked against the corresponding physical intervals. The 995 units partition all 262,156 classified bytes, including 20,508 code bytes. The remaining four single bytes have boundary notes. No readability work deferred. Editorial acceptance was pending at the initial handoff.

Both inputs changed from SHA-256 9e8ea805cb5bdfb68cb044fa91de93039dd34fa7a828e615c7d8147a746dd982 to bbf9312e0ee3679d94793bdfafdcc97e0bb45caf3ae7cea0296ab0fc10afcf7f. Preserved the [previous workspace](../analysis/round-1/commentary/) before preparing a fresh verified baseline. [Migration checks](../analysis/r2/commentary.py) compared the ROM and generated checkpoint, all 647 previously classified region identities, views and evidence, then checked coverage and source boundaries. This script is historical and would overwrite subsequent edits.

Replaced six gap notes with ten regions. See [CreditCarryReturn](source/game.asm#L2548), [ReturnNoContact](source/game.asm#L13354), the two attribute separators and [fixed jump slots](source/game.asm#L15948). Added both encounter rows, two spawn descriptors and three state records from the [area 10 replay](../analysis/redirect/r01-a/results.md). Follow [LeaderRow](source/game.asm#L605) to [TickGuardedLeader](source/game.asm#L10224) and [StartLeaderDefeat](source/game.asm#L8157). Corrected the distinction between area 10 and index nine at the map and briefing transitions. Source provenance headings retain the checkpoint classifications. Artificial replay evidence supplements them.

Both edit batches rebuilt identically. Pre-editorial [verification](verification.json) records ROM SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd and source SHA-256 3fc15a059a2668e34a36d59b9ec53c88fd05c091c1095195005e863a5e6ac604. Refreshed [reading copy](reading-after.asm). See [uncertainties](uncertainties.md).

## Final editorial acceptance · pass-002

[Targeted review](editorial-audit.md) completed after the coordinator accepted the structural stopping decision. [Audit](audit.json) passed all 661 regions and 995 units, rebuilt the complete ROM byte-identically and refreshed the [reading copy](reading-after.asm). The final [source](source/game.asm) SHA-256 is e56ef63c36d4f6d738ab1954401df9dcbd07381462d9b128a55fe2a754b5aa55. The [verification](verification.json) matches original ROM SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd. No outstanding editorial work. Four unresolved physical bytes remain.
