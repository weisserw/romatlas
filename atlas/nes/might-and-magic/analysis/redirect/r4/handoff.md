# Round 4 redirect closure · pass-004

The [saved state](../../state.json), [current map](../../../maps/current.json) and [pass-004](../../../maps/pass-004.json) match SHA-256 `952d55b71588f3ae29a92de043f6bff248d89ebd4532f7c5ca5360d5a1b5e2c7`. Sorting physical intervals by offset gave 1,689 contiguous nonoverlapping regions covering [0, 524304), including the header. Unknown complement `[]`.

All 1,682 [pass-003](../../../maps/pass-003.json) records match by ID and content. The only additions are seven one-byte Manual Data records with zero confidence at physical $1E016, $3B121, $3CBD9, $3CC4B, $3CFD2, $3DAF0 and $3E4CD. They exactly fill the earlier gaps under the [user exception](../../pass-004-handoff.md).

The [prior review](../r3/handoff.md) still applies. The [banked windows](../r3/results.txt) leave both spacing and a possible NOP or RTS viable. The exception settles map treatment only. Meaning and execution remain unresolved. [Commentary](../../../commentary/progress.md) reports no new structural question. No further investigation or replay.

[Lead register](../../leads.json) has nine verified leads and the historical blocked r1-hold inference. No IDs added or updated, no ready leads, no proposed bytes. Return pass-004 unchanged for coordinator audit.
