# Round 2 uncertainties

Bank 11 appears to preserve code from another layout. The local handlers and tables fit each other, but the current external targets include instruction operands. Fragment names describe the apparent local mechanics. No live entry is claimed for the fragment or the three detached tails. Earlier [resource and actor caveats](../analysis/round-1/commentary/uncertainties.md) still apply.

[Redirect checks](../analysis/redirect/r1a/report.md) leave 14 bytes unknown. The two-byte prefix at file $17D40 could include a partial instruction. The three bytes at $157A5 could increment HUD cell $0159 but lack a control-flow link to its use. Nine single $60 bytes could be unused returns or filler. No new discriminating selector or entry was found in the added code. Revisit only with an independent entry, overlapping reader or evidence for the original layout.
