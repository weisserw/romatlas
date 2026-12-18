# Round 3 redirect closeout

The [commentary handoff](../../round3-commentary.md) covers the current source. [Pass-003](../../../maps/pass-003.json), the [current map](../../../maps/current.json) and the [frozen map](../../../commentary/before/mapping.json) match byte for byte. Sorting by physical file offset gave contiguous, nonoverlapping coverage from 0 through 196,623 with no Unknown region. All 1,260 [pass-002](../../../maps/pass-002.json) records match by ID. The 49,365 code and 147,253 evidence-supported non-code bytes are unchanged.

Only IDs 1261–1265 were added. The [source](../../../commentary/source/game.asm) directives at lines 2415, 4966, 12822, 13722 and 27453 match the old [gap boundaries](../r2-exits/controls.txt) at file offsets $0D74–$0D75, $2113, $5CEA, $6337 and $1933A. These six bytes count as Manual Data by user decision, with zero confidence, no labels and no execution views.

The [prior review](../r2-exits/results.md) still applies. The renderer already restores its saved slot, three jumps transfer control without a separate return obligation, and the mask lookup ends before the final byte. Detached exits and residual data remain possible. The [current limitations](../../../commentary/uncertainties.md) identify no new stack path or consumer. Meaning, code versus data and reachability remain unresolved for these bytes.

All eight [leads](../../leads.json) remain verified. None ready, added or updated. Zero bytes proposed or accepted in redirect. No research or runtime experiments resumed. Proceed to editorial audit.
