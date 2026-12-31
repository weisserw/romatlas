# Commentary progress

Prepared verified baseline.

## Round 1, pass-001 — current-source review complete

Prepared from the frozen [map](baseline.json) and [state](phase1-state.json) matching the workspace map and internal state. Reviewed all 917 physical entries, including 691 code regions with 18,008 instructions, 193 data regions, 32 image pages and one explained unknown. [Review](review.json) records 1,350 units including fragments across structural boundaries. No classified ranges deferred. Editorial acceptance followed the redirect review below. No change to the map or classification.

[Assembly](source/game.asm) uses explicit CPU views, named bank calls, split and inline dispatch directories, shared field definitions and scoped scratch aliases. Read the source directly or use the [reading copy](reading-after.asm), whose wrapper adds two lines. Selected checks in source line numbering follow.

* Lines 3793, 3930 and 4690 connect the multipart encounter states, fourth-break condition, reinforcement timer and per-part background updates.
* Lines 5838, 6031, 6271 and 6297 trace cursor selection into repeat prices, a seven-digit comparison, and decimal borrow across spaced tile digits.
* Lines 7814, 8524, 8762 and 8807 follow note timing, envelope and effect ownership, octave normalization and suppression of redundant APU high writes.
* Lines 9674, 9903, 9934 and 10000 trace world projection through signed displacement pairs, wrap rejection and OAM reuse. The frame and offset records follow the clipping exit.
* Lines 15223, 15353 and 15450 connect the attack state and countdown to a four-shot fan with a separately aimed projectile.
* Lines 23865 and 23939 cover quadrant expansion, nibble selection and two-bit palette merging. Lines 24182, 24262 and 24482 connect probes to persistent tile edits. The camera, edit and rendering branches were checked again for misleading arithmetic-derived labels.
* Lines 18062 and 26365 show the interrupt lock, queued audio and deferred service around MMC1 serial writes.

[Verification](verification.json) passed with byte-identical SHA-256 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. Refreshed reading-after.asm after the final source edits. Local helper scripts and note files belong to this baseline only. Do not rerun the composition script over later manual edits.

[Uncertainties](uncertainties.md) cover physical 0x1F2CB and the tested stage-indexed alias.

## Final editorial review of pass-001

[Editorial findings](editorial-audit.md) incorporate [redirect r1](../analysis/redirect/r1/review.md) without any classification changes. [Audit](audit.json) passed for 917 entries and 1,350 units. Fresh verification was byte-identical and the reading copy was refreshed. All source line references above remain current. Whole-ROM classification is incomplete by one byte.
