# Commentary uncertainties

The [redirect review](../analysis/redirect/r1/review.md) and [entry checks](../analysis/redirect/r1/check.log) resolved the proposed tests below. The four intervals still lack distinct code or data contracts.

## Round 2 · pass-002

All intervals below are physical, inclusive. Use [source](source/game.asm) and the [entry ledger](../analysis/investigation.md#entry-ledger-and-scope) with PRG slots [4,5,14,15] for page two, [10,11,14,15] for page five, and [unknown,unknown,14,15] for fixed entries. The [Manual Data exception](../analysis/fallback.md) covers all four spans. Their roles remain unresolved. The notes below retain the round 1 findings.

* 0A6C2–0A6C3 · line 2187, between TestEnvelopeClass and SetSilentLevel. A bit mask would lose its result and flags on the adjacent load. EvaluateShot has a similarly overwritten mask on a fallthrough path, so that observation alone cannot rule out code. Here no entry provides that path. The duty values required to reach these bytes are absent from the command pairs and the adjacent rotating index stops short.
* 16814 · line 15708, after ClearTallyIcons. The eight shot vectors address phase handlers including two distinct return-only slots elsewhere. The preceding loop has its own return. No immediate or split address construction, service stub or shot vector assigns this byte a second role.
* 1CE9D · line 18526, after VerticalBlankEntry. No additional interrupt dispatch or compatible frame was found. NMI restores the interrupted registers and mapper and already returns before this byte. IRQ uses reset.
* 1E292 · line 21367, before PlacementAngles. The eleven indexed values match AimAngles in the training page. The training copy has a direct branch to its preceding return. Both heading lookups index forward from the first angle. The fixed copy lacks an equivalent return path and the matching bytes could reflect copied residue.

Other uncertainties are semantic. The exact visual identities of some result sprites and scripts, reasons for particular spin coefficients and isolated alternate physics entries are unresolved. Arithmetic scratch is reused across modes. The names distinguish local roles where clear. The [ordinary City replay](../analysis/redirect/r1/intro.log) confirmed the opening-class turn award. At frames 937 and 1001 the sequence gave $FF turns and the neutral control stayed at $05. This confirms a counter value only. No trace coverage or unlimited-play inference follows.
