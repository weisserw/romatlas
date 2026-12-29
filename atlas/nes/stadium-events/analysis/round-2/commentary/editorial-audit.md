# Pass-002 editorial acceptance

The [audit](audit.json) passed on the maintained source. All 155 spans
and 508 units are reviewed. The [rebuild](verification.json) matches
all 65,552 bytes. The frozen map and state match the current checkpoint.
The audit refreshed the [reading copy](reading-after.asm).

Reused the [round 2 reading checks](progress.md) for unchanged work,
including packed scores, the lane exit contracts and reflected offsets.
Checked the source locations of every named unit against its definition.
The naming scan passed. Applied the same three standing pose constants
to setup, neutral selection, timing and lane resets. Existing assembly
line anchors remain valid. Reading-copy references now include the
expanded symbols.

The [selector correction](../analysis/redirect/r2-boundaries/review.md)
changes the interpretation of [neutral motion](source/game.asm#L5150).
In the reading copy, lines 5764–5776 show why only the second standing
pose skips the lookup. Jump standing indexes code past the 55-byte array.
Lines 7788 and 8228 show that only tournament lane two uses the result
as an index and that lane normally takes generated motion. No supported
path reaches the disputed byte through this lookup.

Editorial acceptance covers the current source. The three isolated
[unknowns](uncertainties.md) at file $14B9, $324C and $3513 remain raw.
No structural or reachability claims changed.
