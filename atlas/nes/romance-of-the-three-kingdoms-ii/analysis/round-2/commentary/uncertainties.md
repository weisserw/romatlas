# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-002

Only [the six bytes after FrameHook](source/game.asm#L62319) remain Unknown. The service vectors for $13 through $15 demonstrate separately callable adjacent returns elsewhere. [A02](../analysis/redirect/a02/handoff.md) checked hook spacing, table bounds and aliases without finding a selector or a fixed reserve size. A distinct calculated entry or an independently supported patch layout could reopen hook-tail.

Static dispatch supports the trap labels. The script walk found neither $FF nor a default trap selector. No successful recovery from the $FF entry is implied. Synthetic return anchors likewise need no actual fetch via RTS. Earlier [script and resource caveats](../analysis/round-1/commentary/uncertainties.md) still apply to bank-dependent calls, reused RAM, mixed pools, individual sound records and pattern identities. The older nine-gap list is historical.
