# Manual classification in pass-003

The user explicitly authorized a batch exception to structural proof for exactly `[[109059,1]]` in decimal physical ROM offset and length. The saved store, current map and pass-002 agreed on that sole gap before annotation. Region 494 now records generic Data with Manual provenance, confidence 0 and unknown meaning. All 493 earlier regions are unchanged. The map covers 131,088 bytes, of which 131,087 have structural evidence and one relies on this exception.

The interval [109059,109060) is [$1AA03,$1AA04), bank 13 at CPU $A9F3 with PRG banks [12,13,14,15]. EquipItem jumps to ShowNotice, which returns through the existing stack. DiscardItem begins independently at $A9F4. Neither requires the intervening $60. A redundant RTS and incidental residue both fit. The [R2 review](redirect/r2/review.md) still applies to C1-return. No entry, data use or reachability is inferred from the annotation or the identical rebuild.

The [progress ledger](progress.md) records the phase handoffs. The [current map](../maps/current.json) matches the verified pass-003 map with SHA-256 `2153b08ee0ff5de24af698f394ab6efcceebd4da565db45fce0928e58a9f569c`.
