# Commentary progress — round 3, pass-003

Current-source readability complete. Preserved [round 2](../analysis/round-2/commentary/)
before preparing the new baseline. The frozen assembly changed only at
three one-byte directives. Matched all 152 Static regions by physical
extent, kind, views and evidence, reviewed the new Manual Data entries
and checked source references throughout the [inventory](review.json).
All 155 spans and 508 units are reviewed, covering 20,316 code and
45,236 other bytes including the header and four CHR banks. Nothing deferred.

Checks in [source](source/game.asm) and [reading copy](reading-after.asm)
use source / reading line numbers.

* 3313 / 3947, 7686 / 8320 and 8116 / 8750 retain the [open interpretations](uncertainties.md)
  of the three $60 bytes. The user exception changes their classification
  only. The shared exit, paired frame bounds and saved-X contract still hold.
* 5243 / 5877 and 5289 / 5923 trace the two stance writes, marker and
  delay. ReadPad at 89 / 723 uses pad history for new presses. The reason
  for writing three there or at $0190 remains unclear. Both hurdle checks
  starting at 9349 / 9983 still read radii.
* 9635 / 10269 and 9706 / 10340 link named marker indices to capped steps,
  sprite slots and component palettes. 10627 / 11261 and 10705 / 11339
  explain zero-based depth and why the late frame skips a stack pop.

Fresh [verification](verification.json) rebuilt byte-identically. Reading
copy refreshed. Both frozen inputs match pass-003. Editorial audit pending.

[Final acceptance](editorial-audit.md) followed redirect. Strict audit and
fresh verification passed on pass-003. No pending commentary work.
