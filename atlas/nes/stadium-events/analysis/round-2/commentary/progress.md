# Commentary progress — round 2, pass-002

Current-source readability complete. Preserved the [prior commentary](../analysis/round-1/commentary/progress.md)
before preparing the changed baseline. Compared both frozen listings,
retained unaffected reviews by physical extent, kind and evidence, checked
changed dependencies and updated source references. The [inventory](review.json)
partitions 65,552 bytes into 155 reviewed spans with 508 reviewed units.
All 9,381 instructions (20,316 bytes) and 45,233 classified non-code bytes
including four CHR sets are covered. No classified ranges deferred.
Three isolated unknowns have [boundary notes](uncertainties.md).

Reading checks in [game.asm](source/game.asm) and [reading copy](reading-after.asm)
used these respective lines.

* 1554 / 2173 and 2209 / 2828 trace packed hundreds, the totals plane,
  podium activation and player glyphs. EventScoreCount and PackedHundred
  also connect score calculation and saved performance bounds.
* 6931 / 7550 distinguishes the solo contact mask, clock seed and start cue.
  11036 / 11655 explains the opposite track edge from the saved offset.
* 7609 / 8228 follows the unchecked frame index into two paired 32-byte
  lists. Split the former extra pose byte at file $324C.
* 7709 / 8328 documents the alternate store. ReturnFirstCarryClear also
  serves the in-range branch. The wrap path retains carry for the attempt
  counter at 8872 / 9491.
* 8104 / 8723 restores X without publishing a transfer, unlike both
  adjacent first-name paths.

Fresh [verification](verification.json) matched every byte, SHA-256
f72b151c4003e82b06b879c56bddc5eeca336039394c3592d275e88eb890fba4.
Reading copy refreshed. No change to map, state, scenarios or toolkit
findings. [Editorial audit](editorial-audit.md) passed after redirect.
The neutral lookup at 5152 / 5771 now explains the jump standing overread.
The tournament lane gate discards this result. Classification remains incomplete.
