# Round 3 redirect closure

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-003](../../pass3/handoff.md), [current map](../../../maps/current.json) and [state](../../state.json) match SHA256 e8c32ef367edc976f039e690ec3d830198c83f17bf85df7ee4bf5bc0721cfe9e. Sorted physical intervals cover [0,393232) exactly once across 1,843 regions. Unknown complement `[]`. [Current commentary](../../../commentary/handoff.md) complete.

Structural evidence covers 393,231 bytes. Region 1843 alone uses the authorized Manual Data exception at [54716,54717), PRG 6 CPU $95AC in [6,7,14,15], confidence 0.0. The [decoded paths](../../pass1/paths.tsv#L6203) bypass it at $9581 or return at $95AB. The [prior review](../r2-exits/handoff.md) and [coordinator decision](../../terminal.md) still apply. An extra RTS and residue both fit the [boundary](../../../commentary/reading-after.asm#L10738). No new structural or reachability evidence.

[Lead history](../../leads.json) has one verified lead and none ready. Zero bytes proposed or accepted during redirect. No new investigation, replay or toolkit issue. Free space 19 GiB and scratch 1.1 MiB throughout. Final editorial audit pending.
