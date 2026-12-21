# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

- File $199C5, bank 12 at $B9B5. See [SpawnExitObject](source/game.asm#L13703) and [boundary](source/game.asm#L13780). The ten phase values and right shift admit only five heights. Check related dispatch layouts and any computed return targets before treating the following $60 as a sixth entry or an RTS.
- File $1CFCD, bank 14 at $CFBD. See [StartSample](source/game.asm#L10265) and [boundary](source/game.asm#L15111). Enumerate start and length pairs staged by DecodeSample and InstallSampleEffect. Compare the inclusive final address $C000 + 64 × start + 16 × length to this byte, allowing for interrupted playback. A fetch alone would not settle the encoded endpoint.
- Field names describe working roles. Several work arrays overlap. Exact object identities, audio instrument meanings, graphic subjects and uses of the raster tags remain uncertain. Scene and tile directories were matched to consumers where available, with packed records and zero tails kept at their original boundaries. Menu, intro and name aliases denote uses of the same slots.
- The effect scan in [RunPlayFrame](source/game.asm#L15426) starts the comparison byte at zero, then uses A from the scan. No intended priority policy inferred from that test. Name substitution and mode assignment are clear. The mode-one benefit and natural password entry still need gameplay confirmation.

## Round 1 editorial update

The [redirect review](../analysis/redirect/r1/review.md) completed the directory and transfer checks proposed above. No sixth height index was supported. The music endpoints reach $CB50 at most and the selected effect reaches $CFB0. The final thirteen bytes through $CFBD lie beyond the programmed effect, which cannot decide whether the last byte belongs to the stored stream. No transfer establishes either $60 as a return. Reopen on new evidence of a consumer, transfer or matching format.

[Turn exit](source/game.asm#L3132) resets lives to four for either nonzero code before subtracting one. Mode one therefore leaves three lives here. Only mode two passes the [stage skip test](source/game.asm#L20709). Natural password entry remains unconfirmed.
