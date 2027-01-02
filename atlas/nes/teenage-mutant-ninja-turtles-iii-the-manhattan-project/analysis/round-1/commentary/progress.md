# Commentary progress

Prepared verified baseline and completed the first current-source review.

## Round 1 · pass-002

Prepared the first frozen baseline. Reviewed the complete 524,304-byte inventory in [review.json](review.json), comprising 1,557 code regions with 45,941 instructions, 470 data regions, four text sections, 32 physical CHR pages and twelve uncertain intervals. The 3,339 unit records include continuations across evidence boundaries. No unprocessed source ranges remain. The editorial audit remains pending.

The [source](source/game.asm) keeps the physical ordering, distinct views, forced address sizes and opaque data payloads. Symbols cover the memory ports, shared scratch, queue, bank stack, controller edges, scroll and scene state, sound driver, parallel actor arrays, state handlers and table positions. The mechanical notes use local data flow and control targets. I reviewed the expanded [reading copy](reading-after.asm) for missing stages, repeated forms and long instruction runs, then revised the bank wrappers, branch and table names, countdown and frame tests, and multi-stage arithmetic. Some descriptions remain mechanical when the game role is unknown.

Representative paths in source/game.asm, with the reading copy two lines later

- Lines 1077, 4336 and 4438 follow spawn records, parallel frame and delay streams and the reverse slot search with parent-relative displacement.
- Lines 40484, 61110 and 69223 connect the 13 × 256 delay, split cadence and four palette rows to the 16-byte queued update and the NMI command reader.
- Line 54712 follows independent title-code progress bytes through input, end marker and variant gates. Line 65763 follows the six-channel driver through its bank changes.
- Line 69493 follows the two-byte packed decimal score through digit corrections, saturation and award thresholds.
- Lines 70643, 71248 and 71660 cover nested PRG tags, map descriptor fields, tile and attribute queue requests.
- Lines 74886 and 74953 cover signed motion presets and paired distance buckets. Lines 77297 and 77386 follow boot, the foreground shift register, full frames and nested NMI recovery.

- Lines 24728 and 26105 track the hit window, nine-bit subtraction, flags saved through a sound request, state-dependent response and removal of the interrupted action’s return address.
- Lines 53255 and 71248 walk the three cast records and the map pointer fields. The cast paths retain the record offset across setup, override defaults selectively and seed both positions and height flags.
- Lines 15465 and 48471 follow directional offsets and the two-player triangular hit test. Lines 72681 and 73378 trace screen expansion and sprite output. Line 75928 covers two-stage carry propagation and paused IRQ sequencing.
- Lines 18185 and 18826 show how timed row changes select a nametable destination and one of two eight-tile patterns.
- Lines 63026 and 63042 cover the left and right edge test, two-entry control and tile tables, single literal at $2114 and five-byte cursor change. Lines 54104 and 45797 show mask handling, line markers and counted links.

The initial annotated draft and inventory are preserved under analysis/notes1. A second review covered the complete listing again, including status saves, nonlocal exits, repeated pointer reads, table selectors, hardware writes, paths with generic names and long groups between comments. Reviewed the expanded output again after editing, including the longest runs in score, gauge, sound, spawn and interrupt paths. Some short tests and transfers still have literal descriptions when the wider state meaning remains uncertain.

Fresh stock commentary [verification](../analysis/notes1/verification.json) passed after the last source edit. ROM SHA-256 d6dc27e16afd5d2ad151c0d593908aff9e59c9f710d2c559d5f13c856350560e. Refreshed reading-after.asm. The working aids under analysis/notes1 are specific to this initial baseline. Preserve the annotated source itself for future edits. See [limitations](uncertainties.md).
