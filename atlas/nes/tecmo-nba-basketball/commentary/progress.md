# Round 3 commentary handoff · pass-003

Readability complete across the header, 25,712 instruction starts, PRG data and all 32 CHR blocks. All 1,314 regions and 2,067 units reviewed, no deferred ranges. Editorial audit pending.

Preserved the [entire pass-002 tree](../analysis/round-2/commentary/) before preparation. Both frozen inputs changed from pass-002 and now match [pass-003](../maps/pass-003.json). All 1,311 prior map records match exactly, including execution views. Compared physical bounds throughout the new scaffold. The generated assembly differs only by three Manual headers, with unchanged image and layout. Retained names and unit reviews, checked every unit name within eleven lines of its source anchor and updated the three new region summaries. No numeric direct transfers or address-derived symbols surfaced. All non-comment source lines and positions agree with the reviewed pass-002 source.

Checked long spans in the [reading copy](reading-after.asm), including unrolled column writes and paired result counters. Examples in [game.asm](source/game.asm), two lines later in the reading copy:

* 7535–7561 and 32968–33013 connect the prompt pointer and inclusive width to ten writes. At 26513–26594, Y below two selects split target planes by lock state. At 35655–35748 the column return precedes the camera limit selection. All three boundaries now explain the [fallback](uncertainties.md).
* Clarified counted event text and split setup at 3123–3154, the scaled impulse thresholds, cumulative signed shifts and reversal counter at 20629–20755, and the sign indices into the contact masks at 21520–21553.

Fresh [verification](verification.json) passed byte-identically for game.asm SHA-256 e502e3325c3645183c098f02603b1d2059510aad59cb15901fce1307003b7a61. Confirmed the refreshed listing contains the entire source.

## Final editorial acceptance · pass-003

The [strict audit](audit.json) passed all 1,314 regions and 2,067 units. Its [fresh verification](verification.json) rebuilt the original ROM byte for byte and refreshed the [reading copy](reading-after.asm). The digest above remains current. No pending review.

Coordinator checked the event loop at reading lines 3124–3157, cumulative damping and restored motion at 20632–20757, and sign masks at 21520–21555. The two rotations select one mask per axis. The reversal counter starts negative and wraps to zero for one extra halving. Checked the prompt width against the inclusive row loop, the opening scan against its two target pairs and the camera latch against the following thresholds. The [three fallback regions](uncertainties.md) have separate reviewed notes. No named structure or execution is implied.
