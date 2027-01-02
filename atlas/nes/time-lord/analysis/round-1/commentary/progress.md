# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

First working batch for pass-001. Prepared frozen baseline and staged assembly with local notes and symbol work in analysis/c1. Verified byte identical (game.asm 1cf7006890edfbe7c5c28aa16139fb74dc2bad1c05e93cb5dc5eaf3d7a2844d1). Continue commentary. Pending page zero $9951–$AED0, $B877–$D851 and $F995–$FEF7 code, remaining temporary RAM names, data layout improvements and editorial checks across all pages. Review scaffold pending until handoff.

## Round 1 commentary handoff, pass-001

Completed current-source readability across all four 32 KiB AxROM pages and the header. All 713 original scaffold entries reviewed, including the two unexplained single bytes. 1,661 unit fragments represent 1,452 distinct named units. All 15,429 classified instructions covered. Checked the review locations and physical partition, including every code fragment. No classified ranges deferred. Final editorial audit stays pending.

[Reading copy](reading-after.asm) checks and corresponding [assembly](source/game.asm) locations, given as reading / source lines.

- 7989 / 7987 through 8211 / 8209. Type and action directories, two frame arrays, timer carry and change detection. CallActionHook stacks an inline continuation minus one, with the script cursor waiting below it.
- 11838 / 11836 through 12258 / 12256. Draw order selects a slot. The origin tables and facing choose a clipping loop, then ReadContactTrailer updates the extents and attack for overlap checks. The player uses an independent pair format.
- 14160 / 14158. The saved physical caller page and live nametable bit are distinct. Latch writes change the backing of the next fetch. Null or inactive aligned template copies are documented as such.
- 16836 / 16834 and 17319 / 17317. Partial palette fields across attribute row boundaries and the two-screen wrap. 18412 / 18410 covers counted collision records, open Y bounds, tag-dependent stair tests and cursor skips.
- 20196 / 20194 through 20422 / 20420. The pattern decoder reads the first coded byte at header base plus two by biasing its pointer by minus five and refilling at plus seven. Checked MSB-first tree selection and distinct low-to-high source masks in the tile-code reader, including the trailing read after the final output.
- 21169 / 21167 and 21238 / 21236. Overflow clocks four interleaved channels, pitch and duration fields change channel state, effects take precedence over deferred music register writes.

Improved scratch aliases after these checks, including decoder state, collision lists, pursuit, pose, message and ranking fields. Preserved the original binary data locally with named plane and table boundaries. The local analysis/c1 records describe edits against the first frozen source only. Use the maintained source for subsequent work. Do not rerun these first-pass edits over a newer source or review inventory.

[Verification](verification.json) after edits returned byte_identical true for ROM SHA-256 294f348932f34dabe16c7d7f23e0c1ac251eafb8eaa950f50125ae70385d4c40 and source SHA-256 c507228e430f38aac0849f1a209893acbff8390713725cc0f5aec50ef1bcb330. Refreshed reading-after.asm. Baseline map and state match maps/current.json and analysis/state.json. See [uncertainties](uncertainties.md) for redirect. No new toolkit issues.
