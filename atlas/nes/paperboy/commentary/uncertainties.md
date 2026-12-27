# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- [UnassignedSequences](source/game.asm#L6097) covers file $1D2A through $1D46. The runs resemble tile selectors, but the steering routine just returned and player initialization starts independently. Neither direct operands nor the decoded table readers establish a consumer. Retain generic data. A bounded check for an indirect reader is worthwhile only if a new table base or probe suggests one.
- [PointVideo](source/game.asm#L724), [StampInlineGrid](source/game.asm#L1289), the [decimal helpers](source/game.asm#L4946) and [PulseScale](source/game.asm#L7692) have coherent static contracts. The reset path also bypasses PollTasks. No normal entry claim is implied. The direct CHR choices seen in code are zero, one and three. [Bank two](source/game.asm#L8984) has no demonstrated screen association.
- The [street replacements](source/game.asm#L5708) use offsets indexed by selectors five through eight. Both bases fall in preceding pointer words but effective indices land in the eight adjustment bytes. Object names describe motion or tile effects. Window damage, the precise artwork behind hazards and sample names inferred from triggers are interpretations. No specific spoken content is asserted.
- For redirect, the [jump continuation](source/game.asm#L5999) can be checked with an existing training capture if available. At CPU $9C6B inspect the saved steering return and compare the eventual indirect transfer via $CE with the preceding yield call. Static control flow supports reentering the yield, without assuming a natural jump was observed. CNROM PRG slots remain 0, 1, 2, 3.

## Redirect resolution

[Round 1](../analysis/redirect/r1-closure/handoff.md) resolved the landing question. All five steering calls place the preceding yield five bytes before the stacked return. With a forced jump tile, the straight pose saved $9B62 and resumed at $9B65 after landing. A separate artificial transition captured the training selector for bank 3. The sampled pattern prefix alone matches banks 1 and 3. Neither trial establishes natural play.
